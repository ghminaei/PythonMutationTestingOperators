import ast
from .base_operator import BaseOperator
from .utils import is_node_type_call


class MissingConversionImmutableDatatypes(BaseOperator):
    @staticmethod
    def is_pattern(node):
        if is_node_type_call(node, 'str'):
            if len(node.args) == 1 and is_node_literal_int(node.args[0]):
                return True

    @staticmethod
    def mutate(node):
        return node.args[0]


def is_node_literal_int(node):
    return isinstance(node, ast.Constant) and isinstance(node.value, int)
