import ast
import inspect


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
