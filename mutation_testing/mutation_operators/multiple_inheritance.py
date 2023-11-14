import ast

from mutation_testing.mutation_operators.base_operator import BaseOperator


class MultipleInheritance(BaseOperator):
    @staticmethod
    def is_pattern(node):
        if isinstance(node, ast.ClassDef) and len(node.bases) > 1:
            return True
        return False

    @staticmethod
    def mutate(node):
        node.bases = node.bases[::-1]  # Reverse the order of base classes
        return node

    @staticmethod
    def get_operator_name():
        return 'Multiple Inheritance'
