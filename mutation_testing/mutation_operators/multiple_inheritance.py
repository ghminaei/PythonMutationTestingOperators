import ast
import inspect

from mutation_testing.mutation_operators.base_operator import BaseMutationOperator
from mutation_testing.mutation_operators.utils import is_shared_methods_and_fields

from mutation_testing.mutation_exceptions import OperatorIsDynamicError, OperatorMutateError, IsEquivalentError


class MultipleInheritance(BaseMutationOperator):
    hook_name = 'post_call'

    @staticmethod
    def is_pattern(node):
        if isinstance(node, ast.ClassDef) and len(node.bases) > 1:
            return True
        return False

    @staticmethod
    def mutate(node):
        try:
            node.bases = node.bases[::-1]  # Reverse the order of base classes
            return node
        except Exception as e:
            raise OperatorMutateError(e, MultipleInheritance.get_operator_name(), node)

    @staticmethod
    def is_dynamic_pattern(call_data):
        try:
            call = call_data.get("call", None)
            if not inspect.isclass(call):
                return False
            parents = getattr(call, '__bases__', None)
            if len(parents) > 1:
                return is_shared_methods_and_fields(parents)
        except Exception as e:
            raise OperatorIsDynamicError(e, MultipleInheritance.get_operator_name(), call_data)

    @staticmethod
    def is_equivalent_pattern(call_data):
        try:
            call = call_data.get("call", None)
            if not inspect.isclass(call):
                return False
            parents = getattr(call, '__bases__', None)
            if len(parents) > 1:
                return not is_shared_methods_and_fields(parents)
        except Exception as e:
            raise IsEquivalentError(e, MultipleInheritance.get_operator_name(), call_data)

    @staticmethod
    def get_operator_name():
        return 'Multiple Inheritance'

    @staticmethod
    def get_needed_node_type():
        return ast.ClassDef
