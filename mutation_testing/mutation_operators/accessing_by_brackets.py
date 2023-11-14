import ast

from .base_operator import BaseOperator
from .utils import is_node_call


def has_attribute_call_with_var_or_str(node, attribute_name):
    if isinstance(node.func, ast.Attribute):
        if isinstance(node.func.value, ast.Name) and len(node.args) > 0 and isinstance(node.args[0],
                                                                                       (ast.Str, ast.Name)):
            if node.func.attr == attribute_name:
                return True
    return False


class AccessingByBrackets(BaseOperator):
    @staticmethod
    def is_pattern(node):
        if is_node_call(node) and has_attribute_call_with_var_or_str(node, 'get'):
            return True
        return False

    @staticmethod
    def mutate(node):
        dict_node = node.func.value
        key_node = node.args[0]
        return ast.Subscript(
            value=dict_node,
            slice=ast.Index(value=key_node),
            ctx=ast.Load()
        )

    @staticmethod
    def get_operator_name():
        return 'Accessing By Brackets'
