import ast
import inspect


def is_node_call(node):
    return isinstance(node, ast.Call)


def is_node_type_call(node, type_name):
    return is_node_call(node) and hasattr(node.func, 'id') and node.func.id == type_name


def is_node_literal_type(node, type_name):
    return isinstance(node, ast.Constant) and isinstance(node.value, type_name)


def is_node_literal(node):
    return isinstance(node, ast.Constant)


def detect_argument_function_type_mismatch(call_data, func_name, arg_type):
    call = call_data.get("call")
    if getattr(call, '__name__', None) == func_name:
        if type(call_data.get("pos_args")[0]) is not arg_type:
            return True
    return False


def detect_argument_function_type_match(call_data, func_name, arg_type):
    call = call_data.get("call")
    if getattr(call, '__name__', None) == func_name:
        if type(call_data.get("pos_args")[0]) is arg_type:
            return True
    return False


def get_methods_and_fields(class_obj):
    methods_fields = set()

    members = inspect.getmembers(class_obj)
    for name, member in members:
        if inspect.isfunction(member):
            methods_fields.add(name)
        elif not name.startswith("__"):
            methods_fields.add(name)

    for base_class in class_obj.__bases__:
        base_methods_fields = get_methods_and_fields(base_class)
        methods_fields.update(base_methods_fields)

    return methods_fields


def is_shared_methods_and_fields(parent_classes):
    all_methods_fields = []

    for parent_class in parent_classes:
        parent_method_fields = list(get_methods_and_fields(parent_class))
        all_methods_fields.extend(parent_method_fields)

    unique_methods_fields = set(all_methods_fields)

    if len(unique_methods_fields) < len(all_methods_fields):
        return True
    return False
