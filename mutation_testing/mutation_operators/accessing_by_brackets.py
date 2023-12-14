import ast

from .base_operator import BaseOperator
from .utils import is_node_call
from mutation_testing.mutation_exceptions.operator_is_dynamic_error import OperatorIsDynamicError
from mutation_testing.mutation_exceptions.operator_mutate_error import OperatorMutateError


def has_attribute_call_with_var_or_str(node, attribute_name):
    if isinstance(node.func, ast.Attribute):
        if isinstance(node.func.value, ast.Name) and len(node.args) > 0 and isinstance(node.args[0],
                                                                                       (ast.Str, ast.Name)):
            if node.func.attr == attribute_name:
                return True
    return False


class AccessingByBrackets(BaseOperator):
    hook_name = 'post_call'

    @staticmethod
    def is_pattern(node):
        if is_node_call(node) and has_attribute_call_with_var_or_str(node, 'get'):
            return True
        return False

    @staticmethod
    def mutate(node):
        try:
            dict_node = node.func.value
            key_node = node.args[0]
            return ast.Subscript(
                value=dict_node,
                slice=ast.Index(value=key_node),
                ctx=ast.Load()
            )
        except Exception as e:
            raise OperatorMutateError(e, AccessingByBrackets.get_operator_name(), node)

    @staticmethod
    def is_dynamic_pattern(call_data):
        try:
            if "call" not in call_data.keys():
                raise AttributeError("call_data does not contain call key")
            if call_data.get("call").__name__ == 'get':
                key = type(call_data.get("pos_args")[0])
                base = call_data.get("call").__self__
                if type(base) is dict and key in base.keys():
                    return True
        except AttributeError as e:
            print("AttributeError in AccessingByBrackets is_dynamic_pattern", e)
            return False

    @staticmethod
    def is_equivalent_pattern(call_data):
        try:
            if "call" not in call_data.keys():
                raise AttributeError("call_data does not contain call key")
            if call_data.get("call").__name__ == 'get':
                key = type(call_data.get("pos_args")[0])
                base = call_data.get("call").__self__
                if type(base) is dict and key not in base.keys():
                    return True
        except AttributeError as e:
            print("AttributeError in AccessingByBrackets is_equivalent_pattern", e)
        return False

    @staticmethod
    def get_operator_name():
        return 'Accessing By Brackets'

    @staticmethod
    def get_needed_node_type():
        return ast.Call
