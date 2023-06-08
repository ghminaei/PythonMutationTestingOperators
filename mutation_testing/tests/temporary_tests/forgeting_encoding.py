import unittest


class TestEncoding(unittest.TestCase):

    def test_file_reading_encoding(self):
        code_before_mutation = """
        f = open("test.txt", encoding="ascii")
        """
        code_after_mutation = """
        f = open("test.txt")
        """
        result = None
        self.assertEqual(result, code_after_mutation)

    def test_str_encoding(self):
        code_before_mutation = """
        s = "😺😸😹😻😼😽🙀😿😾"
        e = s.encode("utf-16")
        """
        code_after_mutation = """
        s = "😺😸😹😻😼😽🙀😿😾"
        e = s.encode()
        """
        result = None
        self.assertEqual(result, code_after_mutation)

    def test_default_encoding(self):
        code_before_mutation = """
        s = "test"
        e = s.encode('utf-8')
        """
        result = None
        self.assertEqual(result, code_before_mutation)

    def test_no_value_encoding(self):
        code_before_mutation = """
        s = "test"
        e = s.encode()
        """
        result = None
        self.assertEqual(result, code_before_mutation)

# todo: maybe change utf-8 to a non-default encoding
