import ast
from .base_operator import BaseOperator


class ChangeUnpackingOrder(BaseOperator):
    hook_name = '_return'

    @staticmethod
    def is_pattern(node):
        if isinstance(node, ast.Return):
            if isinstance(node.value, ast.Tuple) and len(node.value.elts) > 1:
                return True
        return False

    @staticmethod
    def mutate(node):
        try:
            node.value.elts = node.value.elts[::-1]
        except AttributeError as e:
            print("AttributeError in ChangeUnpackingOrder mutate", e)
        except Exception as e:
            print("Exception in ChangeUnpackingOrder mutate", e)
        return node

    @staticmethod
    def is_dynamic_pattern(call_data):
        try:
            if "value" not in call_data.keys():
                raise AttributeError("call_data does not contain value key")
            if isinstance(call_data.get("value"), tuple) and len(call_data.get("value")) > 1:
                return True
        except AttributeError as e:
            print("AttributeError in ChangeUnpackingOrder is_dynamic_pattern", e)
        return False

    @staticmethod
    def is_equivalent_pattern(call_data):
        return False

    @staticmethod
    def get_operator_name():
        return 'Change Unpacking Order'

    @staticmethod
    def get_needed_node_type():
        return ast.Return
