import ast

from .base_operator import BaseMutationOperator
from .utils import (is_node_type_call, is_node_literal_type, detect_argument_function_type_mismatch, is_node_literal,
                    detect_argument_function_type_match)

from mutation_testing.mutation_exceptions import OperatorIsDynamicError, OperatorMutateError, IsEquivalentError


class MissingConversionImmutableDatatypes(BaseMutationOperator):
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
        try:
            return node.args[0]
        except Exception as e:
            raise OperatorMutateError(e, MissingConversionImmutableDatatypes.get_operator_name(), node)

    @staticmethod
    def is_dynamic_pattern(call_data):
        try:
            return (
                    detect_argument_function_type_mismatch(call_data, "str", str) or
                    detect_argument_function_type_mismatch(call_data, "float", float) or
                    detect_argument_function_type_mismatch(call_data, "int", int)
            )
        except Exception as e:
            raise OperatorIsDynamicError(e, MissingConversionImmutableDatatypes.get_operator_name(), call_data)

    @staticmethod
    def is_equivalent_pattern(call_data):
        try:
            return (
                    detect_argument_function_type_match(call_data, "str", str) or
                    detect_argument_function_type_match(call_data, "float", float) or
                    detect_argument_function_type_match(call_data, "int", int)
            )
        except Exception as e:
            raise IsEquivalentError(e, MissingConversionImmutableDatatypes.get_operator_name(), call_data)

    @staticmethod
    def get_operator_name():
        return 'Missing Conversion Immutable Datatypes'

    @staticmethod
    def get_needed_node_type():
        return ast.Call
