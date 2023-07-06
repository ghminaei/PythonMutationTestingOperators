import ast
from .base_operator import BaseOperator
from .utils import is_node_type_call

NON_DEFAULT_ACCESS_MODES = ('w', 'a', 'r+', 'w+', 'a+', 'rb', 'wb', 'ab', 'rb+', 'wb+', 'ab+')


class ForgettingAccessMode(BaseOperator):
    @staticmethod
    def is_pattern(node):
        if is_node_type_call(node, 'open'):
            for keyword in node.keywords:
                if keyword.arg == "mode":
                    if isinstance(keyword.value, ast.Str):
                        access_mode = keyword.value.s
                        return not access_mode.startswith("r")
                    elif isinstance(keyword.value, ast.Name):
                        return True
            if len(node.args) >= 2:
                mode_argument = node.args[1]
                if isinstance(mode_argument, ast.Str):
                    access_mode = mode_argument.s
                    return not access_mode.startswith("r")
                elif isinstance(mode_argument, ast.Name):
                    return True
        return False

    @staticmethod
    def mutate(node):
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                for keyword in node.keywords:
                    if keyword.arg == "mode":
                        if isinstance(keyword.value, ast.Str):
                            keyword.value.s = 'r'
                        elif isinstance(keyword.value, ast.Name):
                            keyword.value = ast.Str(s='r')
                if len(node.args) >= 2:
                    mode_argument = node.args[1]
                    if isinstance(mode_argument, ast.Str):
                        mode_argument.s = 'r'
                    elif isinstance(mode_argument, ast.Name):
                        node.args[1] = ast.Str(s='r')
        return node

    def __repr__(self):
        return 'Forgetting Access Mode'


"""
mode is the second argument of open function
it can be in keywords or in args

"""
