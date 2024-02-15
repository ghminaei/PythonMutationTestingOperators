import ast
from .base_operator import BaseMutationOperator
from mutation_testing.mutation_exceptions import OperatorIsDynamicError, OperatorMutateError


class ChangeUnpackingOrder(BaseMutationOperator):
    hook_name = '_return'

    @staticmethod
    def is_pattern(node):
        if isinstance(node, ast.Return):
            if isinstance(node.value, ast.Tuple) and len(node.value.elts) > 1:
                return True
        return False

    @staticmethod
    def mutate(node):
        try:
            node.value.elts = node.value.elts[::-1]
        except Exception as e:
            raise OperatorMutateError(e, ChangeUnpackingOrder.get_operator_name(), node)
        return node

    @staticmethod
    def is_dynamic_pattern(call_data):
        try:
            if "value" not in call_data.keys():
                raise AttributeError("call_data does not contain value key")
            if isinstance(call_data.get("value"), tuple) and len(call_data.get("value")) > 1:
                return True
        except Exception as e:
            raise OperatorIsDynamicError(e, ChangeUnpackingOrder.get_operator_name(), call_data)
        return False

    @staticmethod
    def is_equivalent_pattern(call_data):
        return False

    @staticmethod
    def get_operator_name():
        return 'Change Unpacking Order'

    @staticmethod
    def get_needed_node_type():
        return ast.Return
