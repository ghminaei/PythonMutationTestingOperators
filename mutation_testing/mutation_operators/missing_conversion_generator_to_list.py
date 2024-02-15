import ast

from .base_operator import BaseMutationOperator
from .utils import is_node_type_call, detect_argument_function_type_mismatch, detect_argument_function_type_match
from mutation_testing.mutation_exceptions import OperatorIsDynamicError, OperatorMutateError, IsEquivalentError


class MissingConversionGeneratorToList(BaseMutationOperator):
    is_only_static = False
    hook_name = 'post_call'

    @staticmethod
    def is_pattern(node):
        if is_node_type_call(node, 'list'):
            if len(node.args) == 1 and is_node_map_or_range(node.args[0]):
                return True
            elif len(node.args) == 1:
                return True

        return False

    @staticmethod
    def is_dynamic_pattern(call_data):
        try:
            if detect_argument_function_type_mismatch(call_data, "list", list):
                if is_arg_instance_map_range_dict_items(call_data.get("pos_args")[0]):
                    return True
            return False
        except Exception as e:
            raise OperatorIsDynamicError(e, MissingConversionGeneratorToList.get_operator_name(), call_data)

    @staticmethod
    def is_equivalent_pattern(call_data):
        try:
            return detect_argument_function_type_match(call_data, "list", list)
        except Exception as e:
            raise IsEquivalentError(e, MissingConversionGeneratorToList.get_operator_name(), call_data)

    @staticmethod
    def mutate(node):
        try:
            return node.args[0]
        except Exception as e:
            raise OperatorMutateError(e, MissingConversionGeneratorToList.get_operator_name(), node)

    @staticmethod
    def get_operator_name():
        return 'Missing Conversion Generator To List'

    @staticmethod
    def get_needed_node_type():
        return ast.Call


def is_node_map_or_range(node):
    return is_node_type_call(node, 'map') or is_node_type_call(node, 'range')


def is_arg_instance_map_range_dict_items(arg):
    return (
            isinstance(arg, map) or
            isinstance(arg, range) or
            isinstance(arg, type({}.keys())) or
            isinstance(arg, type({}.values()))
    )
