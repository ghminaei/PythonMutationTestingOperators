import ast
import inspect

from mutation_testing.mutation_operators.base_operator import BaseOperator
from mutation_testing.mutation_operators.utils import is_shared_methods_and_fields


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
    def is_dynamic_pattern(call_data):
        call = call_data.get("call")
        try:
            parents = call.__thisclass__.__bases__
        except AttributeError:
            return False
        if len(parents) > 1:
            return is_shared_methods_and_fields(parents)

    @staticmethod
    def is_equivalent_pattern(call_data):
        call = call_data.get("call")
        try:
            parents = call.__thisclass__.__bases__
        except AttributeError:
            return False
        if len(parents) > 1:
            return not is_shared_methods_and_fields(parents)

    @staticmethod
    def get_operator_name():
        return 'Multiple Inheritance'
