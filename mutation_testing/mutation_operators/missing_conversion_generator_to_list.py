import ast
from .base_operator import BaseOperator


class MissingConversionGeneratorToList(BaseOperator):
    @staticmethod
    def is_pattern(node):
        if is_node_list_call(node):
            if len(node.args) == 1 and is_node_map_or_range(node.args[0]):
                return True
        return False

    @staticmethod
    def mutate(node):
        return node.args[0]


def is_node_call(node):
    return isinstance(node, ast.Call)


def is_node_map_or_range(node):
    return is_node_call(node) and hasattr(node.func, 'id') and (node.func.id == 'map' or node.func.id == 'range')


def is_node_list_call(node):
    return is_node_call(node) and hasattr(node.func, 'id') and node.func.id == 'list'
