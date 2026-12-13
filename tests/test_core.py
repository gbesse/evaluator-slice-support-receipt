import unittest
from evaluator_slice_support_receipt import run
fixture = {'rows': [{'id': 'x', 'slice': 'small', 'label': None, 'prediction': 'a'}, {'id': 'y', 'slice': 'large', 'label': 'b', 'prediction': 'b'}]}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'slices': [{'slice': 'large', 'total': 1, 'labeled': 1, 'correct': 1, 'accuracy': 1.0}, {'slice': 'small', 'total': 1, 'labeled': 0, 'correct': 0, 'accuracy': None}]})
    
    def test_duplicate_examples_fail(self):
        row={"id":"a","slice":"x","label":"b","prediction":"b"}
        with self.assertRaises(ValueError):
            run({"rows":[row,row]})
