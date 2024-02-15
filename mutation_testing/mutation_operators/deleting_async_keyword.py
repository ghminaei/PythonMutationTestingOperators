import ast
import inspect

from .base_operator import BaseMutationOperator


class DeletingAsyncKeyword(BaseMutationOperator):
    hook_name = 'post_call'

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
    def is_dynamic_pattern(call_data):
        call = call_data.get('call', None)
        return inspect.iscoroutinefunction(call)

    @staticmethod
    def is_equivalent_pattern(call_data):
        # return true if the function is async and there is an await statement
        call = call_data.get('call', None)
        print("call", call)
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

    @staticmethod
    def get_needed_node_type():
        return ast.AsyncFunctionDef
