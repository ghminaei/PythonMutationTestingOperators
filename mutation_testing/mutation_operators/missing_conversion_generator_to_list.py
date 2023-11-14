from .base_operator import BaseOperator
from .utils import is_node_type_call


class MissingConversionGeneratorToList(BaseOperator):
    @staticmethod
    def is_pattern(node):
        if is_node_type_call(node, 'list'):
            if len(node.args) == 1 and is_node_map_or_range(node.args[0]):
                return True
        return False

    @staticmethod
    def mutate(node):
        return node.args[0]

    @staticmethod
    def get_operator_name():
        return 'Missing Conversion Generator To List'


def is_node_map_or_range(node):
    return is_node_type_call(node, 'map') or is_node_type_call(node, 'range')
