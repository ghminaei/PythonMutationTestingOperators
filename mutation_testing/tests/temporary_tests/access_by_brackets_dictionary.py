import unittest


class TestAccessByBracketsDictionary(unittest.TestCase):

    def test_get_method_without_default_value(self):
        code_before_mutation = """
        d = {"test": 1}
        print(d.get("test"))
        """
        code_after_mutation = """
        d = {"test": 1}
        print(d["test"])
        """
        result = None
        self.assertEqual(result, code_after_mutation)

    def test_get_method_with_default_value(self):
        code_before_mutation = """
        d = {"test": 1}
        print(d.get("test", 2))
        """
        result = None
        self.assertEqual(result, code_before_mutation)
