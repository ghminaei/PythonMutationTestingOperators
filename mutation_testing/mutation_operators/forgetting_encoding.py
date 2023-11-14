import ast
from .base_operator import BaseOperator
from .utils import is_node_type_call


class ForgettingEncoding(BaseOperator):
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

    @staticmethod
    def get_operator_name():
        return 'Forgetting Encoding'
