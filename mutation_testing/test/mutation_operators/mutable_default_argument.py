import unittest


class TestMutableDefaultArgument(unittest.TestCase):

    def test_list_mutable_default_argument(self):
        code_before_mutation = """
        def foo(a=None):
            if a is None:
                a = []
            return a
        """
        code_after_mutation = """
        def foo(a=[]):
            return a
        """
        result = None
        self.assertEqual(result, code_after_mutation)

    def test_dictionary_mutable_default_argument(self):
        code_before_mutation = """
        def foo(a=None):
            if a is None:
                a = {}
            return a
        """
        code_after_mutation = """
        def foo(a={}):
            return a
        """
        result = None
        self.assertEqual(result, code_after_mutation)

    def test_non_mutable_default_argument(self):
        code_before_mutation = """
        def foo(a=None):
            if a is None:
                a = ()
            return a
        """
        code_after_mutation = """
        def foo(a=()):
            return a
        """
        result = None
        self.assertEqual(result, code_after_mutation)
