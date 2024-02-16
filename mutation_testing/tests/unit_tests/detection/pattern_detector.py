import unittest
import ast

from mutation_testing.detection.pattern_detector import PatternDetector
from mutation_testing.detection.pattern import Pattern
from mutation_testing.static_analysis import ASTExtractor

code = """def my_function():\n    return 42"""


class MockOperator:
    def is_pattern(self, node):
        return isinstance(node, ast.Num) and node.n == 42


class TestPatternDetector(unittest.TestCase):
    def test_empty_detector(self):
        detector = PatternDetector([])
        self.assertEqual(len(detector.get_patterns()), 0)

    def test_single_pattern(self):
        operator = MockOperator()
        detector = PatternDetector([operator])
        ast_extractor = ASTExtractor()
        ast_extractor.visit(ast.parse(code))
        for node in ast_extractor.get_nodes():
            detector.detect(node, "test.py")
        patterns = detector.get_patterns()
        self.assertEqual(len(patterns), 1)
        self.assertIsInstance(patterns[0], Pattern)
        self.assertEqual(patterns[0].line, 2)
        self.assertEqual(patterns[0].operator, operator)

    def test_no_pattern_detected(self):
        operator = MockOperator()
        detector = PatternDetector([operator])
        node = ast.Str(s="This is not a pattern")
        detector.detect(node, "test.py")
        patterns = detector.get_patterns()
        self.assertEqual(len(patterns), 0)
