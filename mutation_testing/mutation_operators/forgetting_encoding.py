import ast

from .base_operator import BaseMutationOperator
from mutation_testing.mutation_exceptions import OperatorIsDynamicError, OperatorMutateError, IsEquivalentError


class ForgettingEncoding(BaseMutationOperator):
    hook_name = 'post_call'

    @staticmethod
    def is_pattern(node):
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
            func_name = None
            args = []
            keywords = {}
            for arg in node.value.args:
                args.append(arg)
            for keyword in node.value.keywords:
                if isinstance(keyword.arg, str):
                    keywords[keyword.arg] = keyword.value
            if isinstance(node.value.func, ast.Name):
                func_name = node.value.func.id
            elif isinstance(node.value.func, ast.Attribute):
                func_name = node.value.func.attr
            if func_name == "open":
                if "encoding" in keywords and keywords["encoding"]:
                    if not isinstance(keywords["encoding"], ast.Constant) or keywords["encoding"].value is not None:
                        if isinstance(keywords["encoding"], ast.Constant) and keywords["encoding"].value == "utf-8":
                            return False
                        return True
                elif len(args) >= 2 and isinstance(args[1], ast.Constant) and args[1].value is not None:
                    if args[1].value == "utf-8":
                        return False
                    return True
                elif "encoding" in keywords and isinstance(keywords["encoding"], ast.Name):
                    return True
        elif isinstance(node, ast.With):
            for item in node.items:
                if isinstance(item.context_expr, ast.Call):
                    func_name = None
                    args = []
                    keywords = {}
                    for arg in item.context_expr.args:
                        args.append(arg)
                    for keyword in item.context_expr.keywords:
                        if isinstance(keyword.arg, str):
                            keywords[keyword.arg] = keyword.value
                    if isinstance(item.context_expr.func, ast.Name):
                        func_name = item.context_expr.func.id
                    elif isinstance(item.context_expr.func, ast.Attribute):
                        func_name = item.context_expr.func.attr
                    if func_name == "open":
                        if "encoding" in keywords and keywords["encoding"]:
                            if not isinstance(keywords["encoding"], ast.Constant) or keywords[
                                "encoding"].value is not None:
                                if isinstance(keywords["encoding"], ast.Constant) and keywords[
                                    "encoding"].value == "utf-8":
                                    return False
                                return True
                        elif len(args) >= 2 and isinstance(args[1], ast.Constant) and args[1].value is not None:
                            if args[1].value == "utf-8":
                                return False
                            return True
                        elif "encoding" in keywords and isinstance(keywords["encoding"], ast.Name):
                            return True
        return False

    @staticmethod
    def mutate(node):
        try:
            if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
                if isinstance(node.value.func, ast.Name) or isinstance(node.value.func, ast.Attribute):
                    for keyword in node.value.keywords:
                        if keyword.arg == "encoding":
                            keyword.value = ast.Constant(value="utf-8", kind=None)
                            return node
                    args = node.value.args
                    if len(args) >= 2 and isinstance(args[1], ast.Constant):
                        args[1] = ast.Constant(value="utf-8", kind=None)
                        return node
            elif isinstance(node, ast.With):
                for item in node.items:
                    if isinstance(item.context_expr, ast.Call):
                        if isinstance(item.context_expr.func, ast.Name) or isinstance(item.context_expr.func,
                                                                                      ast.Attribute):
                            for keyword in item.context_expr.keywords:
                                if keyword.arg == "encoding":
                                    keyword.value = ast.Constant(value="utf-8", kind=None)
                                    return node
                            args = item.context_expr.args
                            if len(args) >= 2 and isinstance(args[1], ast.Constant):
                                args[1] = ast.Constant(value="utf-8", kind=None)
                                return node
            return node
        except Exception as e:
            raise OperatorMutateError(e, ForgettingEncoding.get_operator_name(), node)

    @staticmethod
    def is_dynamic_pattern(call_data):
        try:
            if is_encoding_functions(call_data):
                encoding = does_encoding_argument_exist(call_data)
                if encoding and encoding != 'utf-8':
                    return True
            return False
        except Exception as e:
            raise OperatorIsDynamicError(e, ForgettingEncoding.get_operator_name(), call_data)

    @staticmethod
    def is_equivalent_pattern(call_data):
        try:
            if is_encoding_functions(call_data):
                encoding = does_encoding_argument_exist(call_data)
                if encoding and encoding == 'utf-8':
                    return True
            return False
        except Exception as e:
            raise IsEquivalentError(e, ForgettingEncoding.get_operator_name(), call_data)

    @staticmethod
    def get_operator_name():
        return 'Forgetting Encoding'

    @staticmethod
    def get_needed_node_type():
        return ast.Call


def is_encoding_functions(call_data):
    return (
            has_name(call_data, 'encode') or
            has_name(call_data, 'decode') or
            has_name(call_data, 'open') or
            has_name(call_data, 'bytes') or
            has_name(call_data, 'bytearray') or
            has_name(call_data, 'str')
    )


def has_name(call_data, name):
    return call_data.get("call").__name__ == name


function_arg_idx_map = {
    "encode": 0,
    "decode": 0,
    "open": 2,
    "bytes": 1,
    "bytearray": 1,
    "str": 1
}


def does_encoding_argument_exist(call_data):
    encoding = None
    func_name = call_data.get("call").__name__
    possible_idx = function_arg_idx_map[func_name]
    if call_data.get("kw_args"):
        encoding = call_data.get("kw_args").get("encoding")
    if not encoding and call_data.get("pos_args") and len(call_data.get("pos_args")) >= possible_idx + 1:
        encoding = call_data.get("pos_args")[possible_idx]
    return encoding
