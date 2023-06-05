import unittest


class TestImmutableDatatypeConversion(unittest.TestCase):
    def test_literal_str_and_int_exist(self):
        code_before_mutation = """
        a = 5
        print(str(a))
        """
        code_after_mutation = """
        a = 5
        print(a)
        """
        result = None  # run method
        self.assertEqual(result, code_after_mutation)

    def test_literal_str_and_var_int(self):
        code_before_mutation = """
        def foo(int_var):
            return str(int_var)
        foo(5)
        """
        code_after_mutation = """
        def foo(int_var):
            return int_var
        foo(5)
        """
        result = None
        self.assertEqual(result, code_after_mutation)

    def test_var_str_and_var_int(self):
        code_before_mutation = """
        def bar(var):
            return str(var)
        def foo(int_var):
            return bar(int_var)
        foo(5)
        """
        code_after_mutation = """
        def foo(int_var):
            return int_var
        foo(5)
        """
        result = None
        self.assertEqual(result, code_after_mutation)

    def test_str_to_str_conversion(self):
        code_before_mutation = """
        def foo(var):
            return str(var)
        foo("test")
        """
        # should not be mutated
        result = None
        self.assertEqual(result, code_before_mutation)

# todo: think about other datatype conversions
