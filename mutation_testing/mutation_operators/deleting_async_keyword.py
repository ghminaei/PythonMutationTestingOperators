import ast

from .base_operator import BaseOperator


class DeletingAsyncKeyword(BaseOperator):
    @staticmethod
    def is_pattern(node):
        if isinstance(node, ast.AsyncFunctionDef):
            async_function_body = node.body
            for stmt in async_function_body:
                if isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Await):
                    return False
            return True
        return False

    @staticmethod
    def mutate(node):
        new_node = ast.FunctionDef()
        for var in vars(node):
            setattr(new_node, var, getattr(node, var))
        return new_node

    @staticmethod
    def get_operator_name():
        return 'Deleting Async Keyword'
