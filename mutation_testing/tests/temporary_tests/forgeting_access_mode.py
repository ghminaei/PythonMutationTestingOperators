import unittest


class TestAccessMode(unittest.TestCase):

    def test_binary_read_access_mode(self):
        code_before_mutation = """
        f = open("test.txt", "rb")
        """
        code_after_mutation = """
        f = open("test.txt")
        """
        result = None
        self.assertEqual(result, code_after_mutation)

    def test_write_access_mode(self):
        code_before_mutation = """
        f = open("tests.txt", "w")
        """
        code_after_mutation = """
        f = open("tests.txt")
        """
        result = None
        self.assertEqual(result, code_after_mutation)

    def test_append_access_mode(self):
        code_before_mutation = """
        f = open("tests.txt", "a")
        """
        code_after_mutation = """
        f = open("tests.txt")
        """
        result = None
        self.assertEqual(result, code_after_mutation)

    def test_default_access_mode(self):
        code_before_mutation = """
        f = open("tests.txt", "r")
        """
        result = None
        self.assertEqual(result, code_before_mutation)

    # todo: think about other file readers
