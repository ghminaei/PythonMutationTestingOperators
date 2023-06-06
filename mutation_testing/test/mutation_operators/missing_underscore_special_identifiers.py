import unittest


class TestSpecialIdentifiers(unittest.TestCase):

    def test_missing_underscore(self):
        code_before_mutation = """
        class Test:
            def foo(self):
                return self.__dict__
        """
        code_after_mutation = """
        class Test:
            def foo(self):
                return self._dict__
        """
        result = None
        self.assertEqual(result, code_after_mutation)

