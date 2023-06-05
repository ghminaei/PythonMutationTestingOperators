import unittest


class TestConversionGeneratorToList(unittest.TestCase):

    def test_literal_list_and_map_exist(self):
        code_before_mutation = """
        def addition(n):
            return n + n
        numbers = (1, 2, 3, 4)
        print(list(map(addition, numbers)))
        """
        code_after_mutation = """
        def addition(n):
            return n + n
        
        numbers = (1, 2, 3, 4)
        print(map(addition, numbers))
        """
        result = None
        self.assertEqual(result, code_after_mutation)

    def test_literal_list_and_var_map(self):
        code_before_mutation = """
        def addition(n):
            return n + n
        
        def mapping(a):
            if a == 0:
                return map
            else:
                return None
        
        numbers = (1, 2, 3, 4)
        print(list(mapping(0)(addition, numbers)))
        """
        code_after_mutation = """
        def addition(n):
            return n + n
        
        def mapping(a):
            if a == 0:
                return map
            else:
                return None
        
        numbers = (1, 2, 3, 4)
        print(mapping(0)(addition, numbers))
        """
        result = None
        self.assertEqual(result, code_after_mutation)

    def test_var_list_and_var_map(self):
        code_before_mutation = """
        def addition(n):
            return n + n
        
        def mapping(a):
            if a == 0:
                return map
            else:
                return None
        
        def conversion_to_list(var):
            return list(var)
        
        numbers = (1, 2, 3, 4)
        print(conversion_to_list(mapping(0)(addition, numbers)))
        """
        code_after_mutation = """
        def addition(n):
            return n + n
            
        def mapping(a):
            if a == 0:
                return map
            else:
                return None
        
        def conversion_to_list(var):
            return list(var)
        
        numbers = (1, 2, 3, 4)
        print(mapping(0)(addition, numbers))
        """
        result = None
        self.assertEqual(result, code_after_mutation)

    def test_making_list_out_of_integers(self):
        code_before_mutation = """
        list([1, 2, 3, 4])
        """
        # should not be mutated
        result = None
        self.assertEqual(result, code_before_mutation)

    # todo: think about other scenarios
