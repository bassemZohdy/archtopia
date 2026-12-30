"""Decision arithmetic must not silently certify incomplete or rounded matrices."""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TOOL = ROOT / 'tools/evaluate/decision_math.py'
sys.path.insert(0, str(TOOL.parent))
import decision_math as math

EXAMPLE = HERE / 'decision-example.md'
TEMPLATE = ROOT / 'plugins/archtopia/skills/architecture-design/specialists/arch-decision/assets/dar-document.md'


class DecisionMathTests(unittest.TestCase):
    def setUp(self):
        self.data = math.extract_json_block(EXAMPLE.read_text(encoding='utf-8'))

    def test_completed_example(self):
        self.assertEqual(math.validate_data(self.data), [])

    @unittest.skipUnless(TEMPLATE.is_file(), 'the plugin does not have the file yet')
    def test_example_in_the_template_of_the_plugin(self):
        self.assertEqual(math.validate_file(TEMPLATE), [])

    def test_missing_unknown_and_duplicate_criteria(self):
        for kind in ('missing', 'unknown', 'duplicate'):
            data = deepcopy(self.data)
            if kind == 'missing':
                del data['scores']['PostgreSQL']['C1']
            elif kind == 'unknown':
                data['scores']['PostgreSQL']['unknown'] = {'raw': 5, 'weighted': 0}
            else:
                data['scored_criteria'].append(data['scored_criteria'][0])
            with self.subTest(kind=kind):
                self.assertTrue(math.validate_data(data))

    def test_empty_matrices_and_malformed_values_fail_closed(self):
        for value in (None, [], {}, {'scored_criteria': []}, {'scored_criteria': [None]}):
            with self.subTest(value=value):
                self.assertTrue(math.validate_data(value))
        for value in (True, float('nan'), float('inf'), -1, 6, '4', None):
            data = deepcopy(self.data)
            data['scores']['PostgreSQL']['C1']['raw'] = value
            with self.subTest(value=value):
                self.assertTrue(math.validate_data(data))

    def test_weights_and_declared_totals_must_be_complete(self):
        for field in ('scores', 'total_scores', 'ranking'):
            data = deepcopy(self.data)
            data[field] = {} if field != 'ranking' else []
            self.assertTrue(math.validate_data(data))
        data = deepcopy(self.data)
        data['scored_criteria'][0]['weight'] = True
        self.assertTrue(math.validate_data(data))

    def test_totals_round_after_summing_not_before(self):
        data = {'scored_criteria': [{'id': 'a', 'weight': 33.33}, {'id': 'b', 'weight': 33.33}, {'id': 'c', 'weight': 33.34}],
                'scores': {'X': {c: {'raw': 1, 'weighted': .33} for c in 'abc'}},
                'total_scores': {'X': 1.00}, 'ranking': ['X']}
        self.assertEqual(math.validate_data(data), [])
        data['total_scores']['X'] = .99
        self.assertTrue(math.validate_data(data))

    def test_displayed_values_round_half_up(self):
        data = {'scored_criteria': [{'id': 'a', 'weight': 50}, {'id': 'b', 'weight': 50}],
                'scores': {'X': {'a': {'raw': 2.01, 'weighted': 1.01}, 'b': {'raw': 0, 'weighted': 0}}},
                'total_scores': {'X': 1.01}, 'ranking': ['X']}
        self.assertEqual(math.validate_data(data), [])
        data['total_scores']['X'] = 1.00
        self.assertTrue(math.validate_data(data))

    def test_ranking_uses_unrounded_totals_and_accepts_exact_ties(self):
        data = {'scored_criteria': [{'id': 'a', 'weight': 100}],
                'scores': {'X': {'a': {'raw': 4.001, 'weighted': 4}}, 'Y': {'a': {'raw': 4.002, 'weighted': 4}}},
                'total_scores': {'X': 4, 'Y': 4}, 'ranking': ['Y', 'X']}
        self.assertEqual(math.validate_data(data), [])
        data['ranking'] = ['X', 'Y']
        self.assertTrue(math.validate_data(data))
        data['scores']['X']['a']['raw'] = 4.002
        self.assertEqual(math.validate_data(data), [])

    def test_invalid_transfer_and_changed_unrelated_weights(self):
        for changes in ({'shift': -10}, {'source_criterion': 'unknown'}, {'target_criterion': 'C1'},
                        {'adjusted_weights': {'C1': 20, 'C2': 35, 'C3': 24, 'C4': 21}},
                        {'adjusted_weights': {'unknown': 0}}):
            data = deepcopy(self.data)
            data['sensitivity']['scenarios'][0].update(changes)
            with self.subTest(changes=changes):
                self.assertTrue(math.validate_data(data))

    def test_sensitivity_cannot_claim_false_stability(self):
        data = deepcopy(self.data)
        data['sensitivity']['scenarios'][0]['ranking_change'] = True
        self.assertTrue(math.validate_data(data))
        data['sensitivity']['scenarios'] = []
        self.assertTrue(math.validate_data(data))

    def test_cli_input_errors_and_ambiguous_summaries(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'bad.md'
            for text in ('No JSON', '```json\n{\n```', '```json\nNaN\n```',
                         '```json\n{"scored_criteria": [], "scored_criteria": []}\n```'):
                path.write_text(text, encoding='utf-8')
                self.assertTrue(math.validate_file(path))
            original = EXAMPLE.read_text(encoding='utf-8')
            path.write_text(original + '\n' + original, encoding='utf-8')
            self.assertTrue(math.validate_file(path))

    def test_exit_codes(self):
        with tempfile.TemporaryDirectory() as temp:
            wrong = Path(temp) / 'wrong.md'
            self.data['total_scores'] = {'PostgreSQL → 16': 1}
            summary = json.dumps(self.data, default=float, ensure_ascii=False)
            wrong.write_text(f'```json\n{summary}\n```\n', encoding='utf-8')

            def run(*arguments):
                return subprocess.run([sys.executable, str(TOOL), *map(str, arguments)], cwd=temp, capture_output=True)
            self.assertEqual(run(EXAMPLE).returncode, 0)
            result = run(EXAMPLE, wrong)
            self.assertEqual(result.returncode, 1)
            self.assertIn(b'baseline: totals must contain', result.stdout)
            self.assertEqual(run().returncode, 2)


if __name__ == '__main__':
    unittest.main()
