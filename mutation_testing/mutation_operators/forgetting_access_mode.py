import ast

from .base_operator import BaseMutationOperator
from .utils import is_node_type_call
from mutation_testing.mutation_exceptions import (
    OperatorIsDynamicError, OperatorMutateError, IsEquivalentError, MutationException)


class ForgettingAccessMode(BaseMutationOperator):
    hook_name = 'post_call'

    @staticmethod
    def is_pattern(node):
        if is_node_type_call(node, 'open'):
            mode_keyword = get_keyword(node, 'mode')
            if mode_keyword:
                return is_access_mode_non_default(mode_keyword.value)
            mode_argument = get_mode_argument(node)
            if mode_argument:
                return is_access_mode_non_default(mode_argument)
        return False

    @staticmethod
    def mutate(node):
        try:
            mode_keyword = get_keyword(node, 'mode')
            mode_argument = get_mode_argument(node)
            if mode_keyword:
                change_access_mode(mode_keyword.value, 'r')
            elif mode_argument:
                change_access_mode(mode_argument, 'r')
            return node
        except Exception as e:
            raise OperatorMutateError(e, ForgettingAccessMode.get_operator_name(), node)

    @staticmethod
    def get_operator_name():
        return 'Forgetting Access Mode'

    @staticmethod
    def is_dynamic_pattern(call_data):
        try:
            mode = does_mode_argument_exist(call_data)
            if mode and mode != 'r':
                return True
            return False
        except Exception as e:
            raise OperatorIsDynamicError(e, ForgettingAccessMode.get_operator_name(), call_data)

    @staticmethod
    def is_equivalent_pattern(call_data):
        try:
            mode = does_mode_argument_exist(call_data)
            if mode and mode == 'r':
                return True
            return False
        except Exception as e:
            raise IsEquivalentError(e, ForgettingAccessMode.get_operator_name(), call_data)

    @staticmethod
    def get_needed_node_type():
        return ast.Call


def does_mode_argument_exist(call_data):
    try:
        mode = None
        if call_data.get("call").__name__ == 'open':
            if call_data.get("keywords"):
                mode = call_data.get("keywords").get("mode")
            elif call_data.get("pos_args") and len(call_data.get("pos_args")) >= 2:
                mode = call_data.get("pos_args")[1]
        return mode
    except Exception as e:
        raise MutationException("Error in 'does_mode_argument_exist' with call_data: {}".format(call_data), e)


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
