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

    @staticmethod
    def is_dynamic_pattern(call_data):
        call = call_data.get("call")
        pos_args = call_data.get("pos_args")
        if call.__name__ == "str":
            if type(pos_args[0]) is not str:
                return True
        return False

    @staticmethod
    def get_operator_name():
        return 'Missing Conversion Immutable Datatypes'
