import ast
from .base_operator import BaseOperator


class ChangeUnpackingOrder(BaseOperator):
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

    def get_operator_name(self):
        return 'Change Unpacking Order'
