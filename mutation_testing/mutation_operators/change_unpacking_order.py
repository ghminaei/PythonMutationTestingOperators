import ast
from .base_operator import BaseOperator


class ChangeUnpackingOrder(BaseOperator):
    hook_name = '_return'

    @staticmethod
    def is_pattern(node):
        if isinstance(node, ast.Return):
            if isinstance(node.value, ast.Tuple) and len(node.value.elts) > 1:
                return True
        return False

    @staticmethod
    def mutate(node):
        node.value.elts = node.value.elts[::-1]
        return node

    @staticmethod
    def is_dynamic_pattern(call_data):
        if isinstance(call_data.get("value"), tuple) and len(call_data.get("value")) > 1:
            return True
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
