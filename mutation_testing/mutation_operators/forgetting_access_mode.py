import ast
from .base_operator import BaseOperator
from .utils import is_node_type_call


class ForgettingAccessMode(BaseOperator):
    @staticmethod
    def is_pattern(node):
        if is_node_type_call(node, 'open'):
            mode_keyword = get_keyword(node, 'mode')
            if mode_keyword:
                return is_access_mode_non_default(mode_keyword.value)
            mode_argument = get_mode_argument(node)
            if mode_argument:
                print('mode_argument: ', mode_argument)
                return is_access_mode_non_default(mode_argument)
        return False

    @staticmethod
    def mutate(node):
        mode_keyword = get_keyword(node, 'mode')
        mode_argument = get_mode_argument(node)
        if mode_keyword:
            change_access_mode(mode_keyword.value, 'r')
        elif mode_argument:
            change_access_mode(mode_argument, 'r')
        return node

    def __repr__(self):
        return 'Forgetting Access Mode'


def get_keyword(node, keyword_name):
    for keyword in node.keywords:
        if keyword.arg == keyword_name:
            return keyword
    return None


def is_access_mode_non_default(mode_node):
    if isinstance(mode_node, ast.Str):
        access_mode = mode_node.s
        return not access_mode.startswith("r")
    elif isinstance(mode_node, ast.Name):
        return True


def get_mode_argument(node):
    if len(node.args) >= 2:
        return node.args[1]
    return None


def change_access_mode(mode_node, new_mode):
    if isinstance(mode_node, ast.Str):
        mode_node.s = new_mode
    elif isinstance(mode_node, ast.Name):
        mode_node = ast.Str(s=new_mode)


"""
mode is the second argument of open function
it can be in keywords or in args
"""
