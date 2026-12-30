"""Write a small invented project that is complete and ready, for the tests and for trying out the tools.

Usage: python tests/evaluate/example_project.py <new folder>

No real approval is claimed. The files are written with LF on every system.
"""
from copy import deepcopy
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
TOOLS = ROOT / "tools/evaluate"
sys.path.insert(0, str(TOOLS))
from dap.contracts import FILES, RUBRIC, read_json
from dap.hashing import content_hash
from dap.scoring import expected_checks
from dap.snapshot import Snapshot, REQUIRED


CONFIG = {
    "versions": {"framework": "1.0.0", "schema": "2.0.0", "rubric": "1.0.0"},
    "configuration_version": "1.0.0", "scope": "release-1", "baseline_revision": 1,
    "approved_by": "fixture-human", "approval_evidence": "evidence.md#Configuration",
    "artifact_owner": "fixture-human", "delivery_maintainer": "fixture-human",
    "architectural_reviewer": "fixture-human", "periodic_review_owner": "fixture-human",
    "evidence_retention": "one test run",
    "weights": {"requirements_quality": 0.25, "decision_coverage": 0.2, "traceability": 0.35,
                "artifact_completeness": 0.2},
    "governance": {
        "decision_authority": "fixture-human",
        "reviewers": {role: ["fixture-human"] for role in ("architecture", "security", "privacy", "compliance",
                                                           "irreversible", "high_risk", "cross_team", "cost")},
        "risk_categories": "high requires review; uncertainty escalates",
        "cross_team_rule": "any changed cross-team contract", "async_queue_owner": "fixture-human",
        "async_review_due_hours": 72, "cost_threshold": {"amount": 10000, "currency": "AED", "horizon": "annual"}},
    "limits": {"max_interview_rounds": 8, "max_interview_minutes": 120, "periodic_review_days": 90},
}


def write_text(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def write(path, value):
    write_text(path, json.dumps(value, indent=2) + "\n")


def make_project(root):
    root = Path(root)
    root.mkdir(parents=True, exist_ok=True)
    base = dict(owner="fixture-human", source="SRC-001", source_revision="1", revision=1, baseline_revision=1)
    implications = dict(security=False, privacy=False, compliance=False, irreversible=False,
                        high_risk=False, cross_team=False, cost=100, currency="AED", horizon="annual")
    records = {key: [] for key in FILES}
    records["sources"] = [dict(base, id="SRC-001", source="evidence.md", status="confirmed", evidence=["evidence.md#Interview"])]
    records["requirements"] = [dict(base, id="REQ-001", statement="Return the stored greeting to the caller.",
        status="active", type="functional", priority="must", scope="release-1", acceptance_criteria=["GET returns configured greeting"],
        verification_ids=["VER-001"], dependencies=[])]
    records["design_elements"] = [dict(base, id="DES-001", name="Greeting module", status="active", scope="release-1",
        significance="significant", requires_decision=True, decision_ids=["ADR-001"], implications=deepcopy(implications))]
    records["decisions"] = [dict(base, id="ADR-001", status="accepted", scope="release-1", statement="Use a single process.",
        context="One local read operation needs no distributed coordination.", alternatives=["single module", "remote service"],
        criteria=["operational effort", "required latency"], evidence=["evidence.md#Decision"], uncertainty="Synthetic test only",
        consequences=["No network dependency; scale by process replication if required later"], dependencies=[], supersedes=[],
        implications=deepcopy(implications))]
    records["verification"] = [dict(base, id="VER-001", status="planned", method="contract test", acceptance="GET returns stored greeting",
        environment="isolated test process", targets=["REQ-001", "DES-001"], evidence=[])]
    def edge(a, b, kind):
        return dict(from_=a, to=b, type=kind, rationale="Greeting behavior is realized by its module.", evidence=["evidence.md#Trace"])
    for a, b, kind in [("SRC-001", "REQ-001", "source_to_requirement"), ("REQ-001", "DES-001", "requirement_to_design"),
                       ("REQ-001", "ADR-001", "requirement_to_decision"), ("ADR-001", "DES-001", "decision_to_design"),
                       ("DES-001", "VER-001", "design_to_verification")]:
        link = edge(a, b, kind)
        link["from"] = link.pop("from_")
        records["traceability"].append(link)
    for key, path in FILES.items():
        write(root / path, records[key])
    catalog = read_json(RUBRIC)
    sections = catalog["dimensions"]["artifact_completeness"]["arc42_sections"]
    write_text(root / "architecture.md", "# Synthetic greeting architecture\n\n" + "\n".join(
        f"## {i}. {name}\n\nGreeting module DES-001 implements REQ-001 using ADR-001. "
        "VER-001 is a planned contract test. This synthetic fixture declares no external integration.\n"
        for i, name in enumerate(sections, 1)))
    write_text(root / "evidence.md", "# Synthetic evidence\n\nNo real stakeholder or production approval is claimed.\n\n"
        "## Configuration\nFixture human adopts these weights and policy for this test only.\n\n"
        "## Interview\nFixture human confirms the greeting requirement and unchanged scope.\n\n"
        "## Decision\nSingle process meets the local read requirement with fewer dependencies.\n\n"
        "## Trace\nThe greeting requirement is mapped to the module and planned contract test.\n\n"
        "## Assessment\nAll semantic criteria are supplied test inputs, not an autonomous proof.\n\n"
        "## Review\nFixture human approves the single-process choice for this simulation.\n")
    write(root / "process/config.json", CONFIG)
    write(root / "process/state.json", {})
    write(root / "process/reviews.json", [])
    write(root / "process/assessment.json", {})
    write_text(root / "process/history.jsonl", '{"round":1,"event":"synthetic confirmation"}\n')
    write(root / "process/manifest.json", {"files": sorted(REQUIRED | {"evidence.md"})})
    bind_project(root)
    return root


def bind_project(root):
    """Fixture-only simulated re-review; never use this to approve a real baseline."""
    snapshot = Snapshot(root)
    config = snapshot.json("process/config.json")
    records = {k: snapshot.json(v) for k, v in FILES.items()}
    subject = snapshot.subject_hash()
    req_hash = content_hash({k: records[k] for k in ("requirements", "constraints", "sources")})
    state = dict(run_id="synthetic-run", stage="review", mode="create", baseline_revision=1, versions=config["versions"],
                 round=1, elapsed_minutes=5, answered_questions=[], pending_questions=[], gate_results={}, pending_reviews=[],
                 next_action="report synthetic results", subject_hash=subject, blocking_findings=[], mandatory_conflicts=[], incomplete_operations=[],
                 stability=dict(confirmed=True, participants=["fixture-human"], round_id="round-1", before_hash=req_hash,
                                after_hash=req_hash, evidence=["evidence.md#Interview"]))
    write(root / "process/state.json", dict(revision=1, state=state, state_hash=content_hash(state)))
    write(root / "process/reviews.json", [dict(id="review-1", kind="architecture", targets=["ADR-001"], status="approved",
        reviewer="fixture-human", baseline_revision=1, subject_hash=subject, reviewed_at="2026-01-01T00:00:00Z",
        expires_at="2099-01-01T00:00:00Z", evidence=["evidence.md#Review"])])
    checks = expected_checks(records, config, snapshot.json("@rubric"))
    for dimension, rows in checks.items():
        for check in rows:
            check.update(result="pass", baseline_revision=1, subject_hash=subject, assessor="fixture-assessor",
                         evidence=["evidence.md#Assessment"], rationale="Synthetic positive input for this criterion")
            if check["target_id"].startswith("arc42:"):
                sections = snapshot.json("@rubric")["dimensions"]["artifact_completeness"]["arc42_sections"]
                section = check["target_id"].split(":", 1)[1]
                check["evidence"] = [f"architecture.md#{sections.index(section) + 1}. {section}"]
    write(root / "process/assessment.json", checks)


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1].startswith("-") or Path(sys.argv[1]).exists():
        sys.exit("Usage: python tests/evaluate/example_project.py <new folder>")
    print(make_project(sys.argv[1]))
