"""The calculation: scores, gates, evidence, trace links and freshness."""
from __future__ import annotations

from copy import deepcopy
from fractions import Fraction
import json
from pathlib import Path
import random
import re
import tempfile
import time
import unittest

from example_project import bind_project, make_project, write, write_text
from dap.contracts import FILES, ContractError, validate_records, validate_versions, validate_weights
from dap.hashing import content_hash
from dap.scoring import display_score, evaluate_project
from dap.snapshot import Snapshot, anchors, local_path, report_is_stale

# The original regular expressions: the reference that anchors() must reproduce exactly.
REFERENCE_ID = re.compile(r'<[^>]+\bid=["\']([^"\']+)')
REFERENCE_HEADING = re.compile(r"^ {0,3}#{1,6}\s+(.+?)(?:\s+#+)?\s*$")


def reference_anchors(body):
    """Return the anchor set produced by the original regex-based implementation."""
    values = set(REFERENCE_ID.findall(body))
    for line in body.splitlines():
        heading = REFERENCE_HEADING.match(line)
        if heading:
            values.add(" ".join(heading[1].split()))
    return values


def random_texts(seed, tokens, count, max_tokens):
    """Yield reproducible pseudo-random strings assembled from the given tokens."""
    rng = random.Random(seed)
    for _ in range(count):
        yield "".join(rng.choice(tokens) for _ in range(rng.randint(0, max_tokens)))


class EvaluationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="evaluate-tests-")
        self.addCleanup(self.temp.cleanup)
        self.project = make_project(Path(self.temp.name) / "architecture")

    def read(self, path):
        return json.loads((self.project / path).read_text(encoding="utf-8"))

    def change(self, path, update):
        value = self.read(path)
        update(value)
        write(self.project / path, value)

    def test_anchors_match_reference_on_edge_cases(self):
        cases = ['<a id="one" id="two">', '<p data-id="x">', '<a id="a>b">', '<a id="unclosed',
                 '<a id="">', "<a id=''>", '<a id="c" d="e', "x<a\tid='q'>", '<xid="w">', '<<id="v">',
                 '# #', '# Title##', '# Title # #', '# Title   ', '# a  ## ', '#  ', '#   ', '# ',
                 '#######  seven', '    # four', '   # three', '#\u00a0Title\u00a0#', '#\u3000\u3000',
                 '# \u2003x\u2003', '#\tTitle\t#\t', '#x', '#\x1fT\x1f']
        for body in cases:
            self.assertEqual(anchors(body), reference_anchors(body), repr(body))

    def test_anchors_match_reference_on_random_text(self):
        markup = ['<', '>', 'id=', 'i', 'd', '=', '"', "'", ' ', '\t', '\n', '#', 'a', '-', '_']
        headings = ['#', ' ', '\t', 'a', '\u00a0', '\n', '\r', '\x1f', '#']
        for seed, tokens in ((1, markup), (2, headings)):
            for text in random_texts(seed, tokens, 20000, 40):
                self.assertEqual(anchors(text), reference_anchors(text), repr(text))

    def test_anchors_is_linear_on_hostile_text(self):
        size = 1_000_000
        hostile = {
            "less-than": "<" * size,
            "tag-open": "<a " * (size // 3),
            "heading-spaces": "# a" + " " * size + "b",
            "tag-pairs": "<>" * (size // 2),
            "id-without-space": "<xid=" * (size // 5),
            "id-with-attributes": '<a id="b" ' * (size // 10),
        }
        for name, text in hostile.items():
            with self.subTest(pattern=name):
                started = time.perf_counter()
                anchors(text)
                self.assertLess(time.perf_counter() - started, 10)

    def test_deeply_nested_json_pointer_does_not_resolve(self):
        snapshot = Snapshot(self.project)
        snapshot.data["deep.json"] = b"[" * 200000 + b"]" * 200000
        self.assertFalse(snapshot.evidence("deep.json#/0"))

    def test_manifest_rejects_noncanonical_and_generated_path_aliases(self):
        for name in ('./evaluations/report.json', 'evaluations//report.json',
                     'process//config.json', './requirements.json', 'requirements.json/'):
            with self.subTest(name=name), self.assertRaises(ContractError):
                local_path(self.project, name)

    def test_evidence_json_pointer_rejects_negative_and_noncanonical_indices(self):
        snapshot = Snapshot(self.project)
        self.assertTrue(snapshot.evidence('requirements.json#/0/id'))
        for index in ('-1', '00', '+0', ' 0', '0~2'):
            self.assertFalse(snapshot.evidence(f'requirements.json#/{index}/id'), index)

    def test_evidence_fragments_require_headings_pointers_or_quotes(self):
        snapshot = Snapshot(self.project)
        self.assertTrue(snapshot.evidence('evidence.md'))
        self.assertTrue(snapshot.evidence('evidence.md#Interview'))
        self.assertTrue(snapshot.evidence('architecture.md#1. introduction_goals'))
        self.assertTrue(snapshot.evidence('evidence.md#No real stakeholder or production approval is claimed.'))
        for locator in ('evidence.md#e', 'evidence.md#approval', 'evidence.md#Missing heading',
                        'requirements.json#REQ-001', 'requirements.json#statement'):
            self.assertFalse(snapshot.evidence(locator), locator)

    def test_complete_positive_baseline(self):
        report = evaluate_project(self.project)
        self.assertTrue(report["gate"]["ready"], report["findings"])
        self.assertEqual(report["overall_score"], 100)
        self.assertEqual(report["metrics"]["requirements_quality"]["applicable"], 17)
        self.assertEqual(report["metrics"]["decision_coverage"]["applicable"], 10)
        self.assertEqual(report["metrics"]["artifact_completeness"]["applicable"], 60)

    def test_empty_or_placeholder_architecture_is_not_complete(self):
        path = self.project / "architecture.md"
        for body in ("# Only a heading\n", "## 1. introduction_goals\n\nTBD\n"):
            with self.subTest(body=body):
                write_text(path, body)
                bind_project(self.project)
                self.assertFalse(evaluate_project(self.project)["gate"]["ready"])

    def test_arc42_assessments_cannot_reuse_an_unrelated_section(self):
        def reuse(a):
            for check in a["artifact_completeness"]:
                if check["target_id"].startswith("arc42:"):
                    check["evidence"] = ["architecture.md#1. introduction_goals"]
        self.change("process/assessment.json", reuse)
        report = evaluate_project(self.project)
        self.assertFalse(report["gate"]["ready"])
        self.assertEqual(report["metrics"]["artifact_completeness"]["unknown"], 33)

    def test_brownfield_missing_dispositions_remain_blocked(self):
        write(self.project / "process/reviews.json", [])
        before = Snapshot(self.project).manifest
        report = evaluate_project(self.project)
        self.assertEqual(report["overall_score"], 100)
        self.assertFalse(report["gate"]["ready"])
        self.assertEqual(Snapshot(self.project).manifest, before)

    def test_all_na_artifacts_are_unassessable_not_ready(self):
        def exclude(a):
            for check in a["artifact_completeness"]:
                check.update(result="not_applicable", reason="fixture exclusion", authorized_by="fixture-human",
                             authorization_evidence="evidence.md#Review")
        self.change("process/assessment.json", exclude)
        report = evaluate_project(self.project)
        self.assertIsNone(report["overall_score"])
        self.assertFalse(report["gate"]["ready"])

    def test_mandatory_checks_cannot_be_waived(self):
        self.change("process/assessment.json", lambda a: a["requirements_quality"][0].update(result="not_applicable",
                    reason="waive", authorized_by="fixture-human", authorization_evidence="evidence.md#Review"))
        self.assertFalse(evaluate_project(self.project)["gate"]["ready"])

    def test_malformed_state_returns_blocked_report(self):
        write(self.project / "process/state.json", [])
        report = evaluate_project(self.project)
        self.assertFalse(report["gate"]["ready"])
        self.assertIsNone(report["overall_score"])

    def test_executed_verification_requires_evidence(self):
        self.change("verification.json", lambda a: a[0].update(status="passed"))
        self.assertFalse(evaluate_project(self.project)["gate"]["ready"])

    def test_open_or_tampered_state_blocks(self):
        original = self.read("process/state.json")
        for name, change in {
                "pending review": lambda s: s.update(pending_reviews=["overdue-human-review"]),
                "interrupted work": lambda s: s.update(incomplete_operations=["reconcile first"]),
                "blocking finding": lambda s: s.update(blocking_findings=["open"]),
                "conflict": lambda s: s.update(mandatory_conflicts=["REQ-001"]),
                "not confirmed": lambda s: s["stability"].update(confirmed=False),
                "requirements changed": lambda s: s["stability"].update(after_hash="0" * 64),
                "too many rounds": lambda s: s.update(round=9)}.items():
            with self.subTest(name=name):
                envelope = deepcopy(original)
                change(envelope["state"])
                envelope["state_hash"] = content_hash(envelope["state"])
                write(self.project / "process/state.json", envelope)
                report = evaluate_project(self.project)
                self.assertFalse(report["gate"]["ready"])
                self.assertEqual(report["overall_score"], 100)
        original["state"]["next_action"] = "changed without a new hash"
        write(self.project / "process/state.json", original)
        report = evaluate_project(self.project)
        self.assertFalse(report["gate"]["checks"]["structural_integrity"])

    def test_generated_evidence_behind_a_symlink_is_rejected(self):
        write_text(self.project / "evaluations/report.md", "# Generated\n")
        try:
            (self.project / "alias.md").symlink_to(self.project / "evaluations/report.md")
        except OSError:
            self.skipTest("this system does not allow symbolic links")
        with self.assertRaises(ContractError):
            local_path(self.project, "alias.md")

    def test_unresolvable_record_evidence_blocks(self):
        self.change("decisions.json", lambda a: a[0].update(evidence=["missing.md"]))
        bind_project(self.project)
        self.assertFalse(evaluate_project(self.project)["gate"]["ready"])

    def test_failed_checks_block_independent_of_score(self):
        self.change("process/assessment.json", lambda a: a["artifact_completeness"][0].update(result="fail"))
        report = evaluate_project(self.project)
        self.assertFalse(report["gate"]["ready"])
        self.assertGreater(report["overall_score"], 99)

    def test_display_score_rounds_exact_value_half_to_even(self):
        self.assertEqual(display_score(Fraction(1997, 20)), 99.8)
        self.assertEqual(display_score(Fraction(1999, 20)), 100.0)
        self.assertEqual(display_score(Fraction(200, 3)), 66.7)
        # Binary-float rounding of these exact halves would disagree.
        self.assertEqual(display_score(Fraction(1003, 20)), 50.2)
        self.assertEqual(display_score(Fraction(9, 4)), 2.2)

    def test_all_failed_checks_block(self):
        self.change("process/assessment.json", lambda a: [c.update(result="fail") for rows in a.values() for c in rows])
        report = evaluate_project(self.project)
        self.assertFalse(report["gate"]["ready"])
        self.assertEqual(report["overall_score"], 35)

    def test_omitted_checks_are_unknown_not_dropped(self):
        self.change("process/assessment.json", lambda a: a.update(requirements_quality=a["requirements_quality"][:1]))
        report = evaluate_project(self.project)
        self.assertEqual(report["metrics"]["requirements_quality"]["applicable"], 17)
        self.assertEqual(report["metrics"]["requirements_quality"]["unknown"], 16)
        self.assertFalse(report["gate"]["ready"])

    def test_anonymous_duplicate_and_wrong_target_assessments_rejected(self):
        original = self.read("process/assessment.json")
        for kind in ("anonymous", "duplicate", "target"):
            with self.subTest(kind=kind):
                a = deepcopy(original)
                if kind == "anonymous": a["requirements_quality"] = [{"result": "pass"}]
                if kind == "duplicate": a["requirements_quality"].append(a["requirements_quality"][0])
                if kind == "target": a["requirements_quality"][0]["target_id"] = "REQ-999"
                write(self.project / "process/assessment.json", a)
                report = evaluate_project(self.project)
                self.assertFalse(report["gate"]["ready"])
                self.assertIsNone(report["overall_score"])

    def test_empty_required_population_is_unassessable(self):
        for path in ("requirements.json", "design-elements.json", "decisions.json", "verification.json", "traceability.json"):
            write(self.project / path, [])
        bind_project(self.project)
        report = evaluate_project(self.project)
        self.assertFalse(report["gate"]["ready"])
        self.assertIsNone(report["overall_score"])

    def test_pending_security_cannot_be_disabled(self):
        self.change("design-elements.json", lambda a: a[0]["implications"].update(security=True))
        self.change("process/config.json", lambda a: a["governance"].update(security_review_required=False))
        bind_project(self.project)
        report = evaluate_project(self.project)
        self.assertFalse(report["gate"]["ready"])
        self.assertTrue(any("security review" in x for x in report["findings"]))

    def test_all_mandatory_review_categories(self):
        for role in ("privacy", "compliance", "irreversible", "high_risk", "cross_team", "cost"):
            with self.subTest(role=role):
                self.change("design-elements.json", lambda a: a[0]["implications"].update({role: 20000 if role == "cost" else True}))
                bind_project(self.project)
                self.assertFalse(evaluate_project(self.project)["gate"]["ready"])
                self.change("design-elements.json", lambda a: a[0]["implications"].update({role: 100 if role == "cost" else False}))

    def test_invalid_review_identity_hash_expiry(self):
        original = self.read("process/reviews.json")
        for field, value in (("reviewer", "unauthorized"), ("subject_hash", "stale"), ("expires_at", "2020-01-01T00:00:00Z")):
            with self.subTest(field=field):
                rows = [dict(original[0], **{field: value})]
                write(self.project / "process/reviews.json", rows)
                self.assertFalse(evaluate_project(self.project)["gate"]["ready"])

    def test_config_invalid_weights_partial_reporting(self):
        self.change("process/config.json", lambda c: c["weights"].update(traceability=0.2))
        report = evaluate_project(self.project)
        self.assertIsNone(report["overall_score"])
        self.assertIn("requirements_quality", report["metrics"])
        self.assertFalse(report["gate"]["ready"])

    def test_config_finite_weights_and_version(self):
        config = self.read("process/config.json")
        for bad in (True, float("nan"), float("inf"), -1):
            with self.subTest(bad=bad):
                candidate = dict(config, weights=dict(config["weights"], traceability=bad))
                with self.assertRaises(ContractError): validate_weights(candidate["weights"])
        for version in ("1.0.0", "999.0.0"):  # an old format, and one that does not exist
            with self.subTest(version=version):
                config["versions"]["schema"] = version
                with self.assertRaisesRegex(ContractError, "historical assessment unavailable"):
                    validate_versions(config)
                write(self.project / "process/config.json", config)
                report = evaluate_project(self.project)
                self.assertFalse(report["gate"]["ready"])
                self.assertIsNone(report["overall_score"])
                self.assertIn("historical assessment unavailable", report["findings"][0])

    def test_schema_dangling_and_wrong_prefix(self):
        snapshot = Snapshot(self.project)
        records = {k: snapshot.json(v) for k, v in FILES.items()}
        records["requirements"][0]["id"] = "ADR-001"
        with self.assertRaises(ContractError): validate_records(records)
        records["requirements"][0]["id"] = "REQ-001"
        records["traceability"][0]["to"] = "REQ-999"
        with self.assertRaises(ContractError): validate_records(records)

    def test_missing_source_and_verification_break_forward_chain(self):
        self.change("sources.json", lambda a: a[0].update(status="unconfirmed"))
        bind_project(self.project)
        self.assertEqual(evaluate_project(self.project)["metrics"]["forward_traceability"]["score"], 0)
        self.change("sources.json", lambda a: a[0].update(status="confirmed"))
        self.change("traceability.json", lambda a: a.pop())
        bind_project(self.project)
        self.assertEqual(evaluate_project(self.project)["metrics"]["forward_traceability"]["score"], 0)

    def test_adr_path_counts_without_duplicate_reverse_edges(self):
        self.change("traceability.json", lambda links: links.__setitem__(slice(None), [l for l in links if l["type"] != "requirement_to_design"]))
        bind_project(self.project)
        report = evaluate_project(self.project)
        self.assertEqual(report["metrics"]["backward_traceability"]["score"], 100)
        self.assertEqual(report["metrics"]["forward_traceability"]["score"], 100)

    def test_constraint_can_justify_a_design_without_a_duplicate_requirement(self):
        base = {k: self.read("requirements.json")[0][k] for k in
                ("owner", "source", "source_revision", "revision", "baseline_revision", "scope")}
        write(self.project / "constraints.json", [dict(base, id="CON-001", status="active",
              statement="Keep the deployment local.", binding=True, waivable=False, verification_ids=["VER-001"])])
        extra = dict(self.read("design-elements.json")[0], id="DES-002", name="Local boundary",
                     requires_decision=False, decision_ids=[])
        self.change("design-elements.json", lambda a: a.append(extra))
        def link(links):
            for source, target, kind in (("SRC-001", "CON-001", "source_to_constraint"),
                                         ("CON-001", "DES-002", "constraint_to_design")):
                links.append({"from": source, "to": target, "type": kind,
                              "rationale": "Local boundary implements local deployment.", "evidence": ["evidence.md#Trace"]})
        self.change("traceability.json", link)
        bind_project(self.project)
        report = evaluate_project(self.project)
        self.assertEqual(report["metrics"]["backward_traceability"]["numerator"], 2)
        self.assertTrue(report["gate"]["ready"], report["findings"])

    def test_nonwaivable_constraint_exception_blocks(self):
        base = {k: self.read("requirements.json")[0][k] for k in
                ("owner", "source", "source_revision", "revision", "baseline_revision")}
        write(self.project / "constraints.json", [dict(base, id="CON-001", status="active", scope="release-1",
              statement="Binding fixture obligation", binding=True, waivable=False, verification_ids=[])])
        write(self.project / "process/exceptions.json", [dict(base, id="EXC-001", status="approved",
              obligation="CON-001", reason="fixture request", residual_risk="fixture risk", controls=[],
              expires_at="2099-01-01T00:00:00Z", approved_by="fixture-human", evidence=["evidence.md#Review"])])
        bind_project(self.project)
        report = evaluate_project(self.project)
        self.assertFalse(report["gate"]["ready"])
        self.assertTrue(any("EXC-001" in finding for finding in report["findings"]))

    def test_missing_significant_decision_remains_in_denominator(self):
        self.change("design-elements.json", lambda a: a[0]["decision_ids"].append("ADR-999"))
        bind_project(self.project)
        report = evaluate_project(self.project)
        self.assertEqual(report["metrics"]["decision_coverage"]["applicable"], 20)
        self.assertEqual(report["metrics"]["decision_coverage"]["score"], 50)
        self.assertFalse(report["gate"]["ready"])

    def test_scope_and_wont_exclusion(self):
        self.change("requirements.json", lambda a: a[0].update(priority="wont"))
        bind_project(self.project)
        self.assertFalse(evaluate_project(self.project)["assessable"])

    def test_assessment_and_external_configuration_freshness(self):
        report = evaluate_project(self.project)
        self.change("process/assessment.json", lambda a: a["requirements_quality"][0].update(result="fail"))
        self.assertTrue(report_is_stale(self.project, report))
        external = Path(self.temp.name) / "policy.json"
        write(external, self.read("process/config.json"))
        report = evaluate_project(self.project, external)
        cfg = json.loads(external.read_text(encoding="utf-8"))
        cfg["weights"] = dict(requirements_quality=0.1, decision_coverage=0.1, traceability=0.7, artifact_completeness=0.1)
        write(external, cfg)
        self.assertTrue(report_is_stale(self.project, report))

    def test_unrelated_and_generated_content_do_not_invalidate(self):
        report = evaluate_project(self.project)
        write_text(self.project / "unrelated.txt", "not assessed")
        self.assertFalse(report_is_stale(self.project, report))
        architecture = self.project / "architecture.md"
        write_text(architecture, architecture.read_text(encoding="utf-8") + "\n<!-- DAP EVALUATION BEGIN -->\ngenerated\n<!-- DAP EVALUATION END -->\n")
        self.assertFalse(report_is_stale(self.project, report))

    def test_subject_change_invalidates_assessments_and_approvals(self):
        self.change("requirements.json", lambda a: a[0].update(statement="Changed intent"))
        report = evaluate_project(self.project)
        self.assertFalse(report["gate"]["ready"])
        self.assertTrue(any("subject changed" in x for x in report["findings"]))

    def test_manifest_traversal_and_missing_assessed_files(self):
        self.change("process/manifest.json", lambda a: a["files"].append("../outside.json"))
        self.assertFalse(evaluate_project(self.project)["gate"]["ready"])

    def test_circular_only_links_do_not_justify_design(self):
        def remove_source(links):
            links[:] = [link for link in links if link["type"] != "source_to_requirement"]
            links.append(dict(links[0], **{"from": "DES-001", "to": "REQ-001", "type": "design_to_requirement"}))
        self.change("traceability.json", remove_source)
        bind_project(self.project)
        report = evaluate_project(self.project)
        self.assertEqual(report["metrics"]["backward_traceability"]["score"], 0)
        self.assertEqual(report["metrics"]["forward_traceability"]["score"], 0)
        self.assertFalse(report["gate"]["ready"])


if __name__ == "__main__":
    unittest.main()
