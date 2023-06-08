import unittest


class TestNotPublicIdentifiers(unittest.TestCase):

    def test_private_declaration(self):
        code_before_mutation = """
        class Test:
            def __init__(self):
                self.__test = 1
        """
        code_after_mutation = """
        class Test:
            def __init__(self):
                self.test = 1
        """
        result = None
        self.assertEqual(result, code_after_mutation)

    def test_private_access(self):
        code_before_mutation = """
        class Test:
            def __init__(self):
                self.__test = 1
            def foo(self):
                print(self.__test)
        """
        code_after_mutation = """
        class Test:
            def __init__(self):
                self.__test = 1
            def foo(self):
                print(self.test)
        """
        result = None
        self.assertEqual(result, code_after_mutation)

    def test_protected_declaration(self):
        code_before_mutation = """
        class Test:
            def __init__(self):
                self._test = 1
        """
        code_after_mutation = """
        class Test:
            def __init__(self):
                self.tests = 1
        """
        result = None
        self.assertEqual(result, code_after_mutation)

    def test_protected_access(self):
        code_before_mutation = """
        class Test:
            def __init__(self):
                self._test = 1
            def foo(self):
                print(self._test)
        """
        code_after_mutation = """
        class Test:
            def __init__(self):
                self._test = 1
            def foo(self):
                print(self.test)
        """
        result = None
        self.assertEqual(result, code_after_mutation)

# todo: add tests for public accesses
