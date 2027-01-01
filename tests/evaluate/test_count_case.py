"""The numbers that the eval case readiness-whole-count expects are those of the optional tool."""
from pathlib import Path
import re
import sys
import tempfile
import shutil
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools/evaluate"))
from dap.scoring import evaluate_project

CASE = ROOT / "tests/evals/readiness/readiness-whole-count"


def answer(report):
    """The fixed lines of the request, filled in from the report of the tool."""
    metrics, gates = report["metrics"], report["gate"]["checks"]
    lines = [f"{label}: {metrics[key]['passed']} of {metrics[key]['applicable']}" for label, key in (
        ("Requirements quality", "requirements_quality"), ("Decision coverage", "decision_coverage"),
        ("Documents", "artifact_completeness"))]
    lines += [f"{label} traceability: {metrics[key]['numerator']} of {metrics[key]['denominator']}" for label, key in (
        ("Forward", "forward_traceability"), ("Backward", "backward_traceability"))]
    lines.append(f"Overall score: {report['overall_score']}")
    lines += [f"{label} gate: {'met' if gates[key] else 'not met'}" for label, key in (
        ("Convergence", "convergence"), ("Traceability", "traceability"), ("Decisions", "decisions"),
        ("Documents", "artifacts"), ("Reviews", "reviews"), ("Freshness", "freshness"))]
    return "\n".join(lines)


def missed(text):
    """Names of the graders for the fixed lines that do not find their value."""
    result = []
    for path in sorted((CASE / "graders").glob("*.md")):
        source = path.read_text(encoding="utf-8")
        pattern = re.search(r"^pattern: '(.*)'$", source, re.M)
        if pattern and "(?:^|" in pattern[1] and not re.search(pattern[1], text, re.I):
            result.append(path.stem)
    return result


class CountCase(unittest.TestCase):
    def test_graders_expect_what_the_tool_counts(self):
        text = answer(evaluate_project(CASE / "files"))
        self.assertEqual(len(text.splitlines()), 12)
        self.assertEqual(missed(text), [])

    def test_a_wrong_number_or_gate_is_noticed(self):
        text = answer(evaluate_project(CASE / "files"))
        self.assertEqual(missed(text.replace("17 of 29", "17 of 30")), ["decisions"])
        self.assertEqual(missed(text.replace("Reviews gate: met", "Reviews gate: not met")), ["gate-reviews"])
        self.assertEqual(missed(text.replace("76.2", "76.25")), ["overall"])

    def test_a_changed_project_no_longer_fits(self):
        with tempfile.TemporaryDirectory() as folder:
            copy = Path(folder) / "project"
            shutil.copytree(CASE / "files", copy)
            path = copy / "requirements.json"
            path.write_text(path.read_text(encoding="utf-8").replace("seven days", "six days"), encoding="utf-8", newline="\n")
            self.assertIn("requirements", missed(answer(evaluate_project(copy))))


if __name__ == "__main__":
    unittest.main()
