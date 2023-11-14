import ast
from .base_operator import BaseOperator
from .utils import is_node_type_call, is_node_literal_type


class MissingConversionImmutableDatatypes(BaseOperator):
    @staticmethod
    def is_pattern(node):
        if is_node_type_call(node, 'str'):
            if len(node.args) == 1 and is_node_literal_type(node.args[0], int):
                return True

        elif is_node_type_call(node, 'str'):
            if len(node.args) == 1 and is_node_literal_type(node.args[0], float):
                return True

        elif is_node_type_call(node, 'int'):
            if len(node.args) == 1 and is_node_literal_type(node.args[0], float):
                return True

        elif is_node_type_call(node, 'int'):
            if len(node.args) == 1 and is_node_literal_type(node.args[0], str):
                return True

        elif is_node_type_call(node, 'float'):
            if len(node.args) == 1 and is_node_literal_type(node.args[0], int):
                return True

        elif is_node_type_call(node, 'float'):
            if len(node.args) == 1 and is_node_literal_type(node.args[0], str):
                return True

    @staticmethod
    def mutate(node):
        return node.args[0]

    def get_operator_name(self):
        return 'Missing Conversion Immutable Datatypes'
