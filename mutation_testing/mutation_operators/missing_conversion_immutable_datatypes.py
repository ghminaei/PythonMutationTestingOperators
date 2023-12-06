import ast

from .base_operator import BaseOperator
from .utils import (is_node_type_call, is_node_literal_type, detect_argument_function_type_mismatch, is_node_literal,
                    detect_argument_function_type_match)


class MissingConversionImmutableDatatypes(BaseOperator):
    is_only_static = False
    hook_name = 'post_call'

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

        elif (is_node_type_call(node, 'str') or
              is_node_type_call(node, 'float') or
              is_node_type_call(node, 'int')):
            if len(node.args) == 1 and not is_node_literal(node.args[0]):
                return True

        return False

    @staticmethod
    def mutate(node):
        return node.args[0]

    @staticmethod
    def is_dynamic_pattern(call_data):
        return (
                detect_argument_function_type_mismatch(call_data, "str", str) or
                detect_argument_function_type_mismatch(call_data, "float", float) or
                detect_argument_function_type_mismatch(call_data, "int", int)
        )

    @staticmethod
    def is_equivalent_pattern(call_data):
        return (
                detect_argument_function_type_match(call_data, "str", str) or
                detect_argument_function_type_match(call_data, "float", float) or
                detect_argument_function_type_match(call_data, "int", int)
        )

    @staticmethod
    def get_operator_name():
        return 'Missing Conversion Immutable Datatypes'

    @staticmethod
    def get_needed_node_type():
        return ast.Call
