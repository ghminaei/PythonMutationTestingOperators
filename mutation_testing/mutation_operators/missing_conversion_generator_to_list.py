from .base_operator import BaseOperator
from .utils import is_node_type_call, detect_argument_function_type_mismatch, detect_argument_function_type_match


class MissingConversionGeneratorToList(BaseOperator):
    is_only_static = False

    @staticmethod
    def is_pattern(node):
        if is_node_type_call(node, 'list'):
            if len(node.args) == 1 and is_node_map_or_range(node.args[0]):
                return True
            elif len(node.args) == 1:
                print("HIT SECOND CONDITION")
                return True

        return False

    @staticmethod
    def is_dynamic_pattern(call_data):
        if detect_argument_function_type_mismatch(call_data, "list", list):
            if is_arg_instance_of_map_or_range(call_data.get("pos_args")[0]):
                return True
        return False

    @staticmethod
    def is_equivalent_pattern(call_data):
        return detect_argument_function_type_match(call_data, "list", list)

    @staticmethod
    def mutate(node):
        return node.args[0]

    @staticmethod
    def get_operator_name():
        return 'Missing Conversion Generator To List'


def is_node_map_or_range(node):
    return is_node_type_call(node, 'map') or is_node_type_call(node, 'range')


def is_arg_instance_of_map_or_range(arg):
    return isinstance(arg, map) or isinstance(arg, range)
