import unittest
import ast

from mutation_testing.static_analysis import ASTExtractor


class TestASTExtractor(unittest.TestCase):
    def test_empty_ast(self):
        code = ""
        tree = ast.parse(code)
        extractor = ASTExtractor()
        extractor.visit(tree)
        nodes = extractor.get_nodes()
        self.assertEqual(len(nodes), 1)  # One node for the entire code

    def test_single_function(self):
        code = "def my_function():\n    pass"
        tree = ast.parse(code)
        extractor = ASTExtractor()
        extractor.visit(tree)
        nodes = extractor.get_nodes()
        self.assertEqual(len(nodes), 4)

    def test_multiple_functions(self):
        code = """def function1():\n\treturn 1\n\ndef function2():\n\treturn 2"""
        tree = ast.parse(code)
        extractor = ASTExtractor()
        extractor.visit(tree)
        nodes = extractor.get_nodes()
        self.assertEqual(len(nodes), 3)  # Three nodes: Module, FunctionDef, FunctionDef

