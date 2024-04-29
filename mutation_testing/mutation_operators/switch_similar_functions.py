import ast

from mutation_testing.mutation_operators import BaseMutationOperator, PatternStatus

SIMILAR_LIST = [
    ('zip', 'zip_longest'),  # add "from itertools import zip_longest" before
    ('map', 'filter'),
    ('remove', 'pop'),  # list.pop(index) -> list.remove(value)
    ('sort', 'sorted'),  # a.sort(arg) -> sorted(a, arg)
    ('extend', 'append'),  # if the function is 'append' then the arg should be iterable
    ('copy', 'deepcopy'),  # from copy import deepcopy
    ('isinstance', 'issubclass'),
    ('isdigit', 'isnumeric', 'isdecimal')
]

ITERABLE_TYPES = (ast.List, ast.Tuple, ast.Set, ast.Dict)


class SwitchSimilarFunctions(BaseMutationOperator):
    def __init__(self):
        super().__init__(
            static_analysis=True,
            dynamic_analysis=False,
        )

    @staticmethod
    def _is_static_pattern(node):
        if is_node_call(node):
            node_name = get_node_name(node)
            for similar_pair in SIMILAR_LIST:

                if node_name in similar_pair:
                    if node_name == 'append':
                        if len(node.args) == 1 and isinstance(node.args[0],
                                                              ITERABLE_TYPES):
                            return PatternStatus.STATIC
                    else:
                        return PatternStatus.STATIC
        return PatternStatus.NOT_FOUND

    @staticmethod
    def mutate(node, **kwargs):
        if is_node_call(node):

            for similar_pair in SIMILAR_LIST:
                node_name = get_node_name(node)
                if node_name in similar_pair:
                    index = similar_pair.index(node_name)
                    candidate = similar_pair[1 - index]
                    return create_new_node(node, candidate, **kwargs)
        return node


def get_node_name(node):
    if hasattr(node, 'func') and hasattr(node.func, 'id'):
        node_name = node.func.id
    elif hasattr(node, 'func') and hasattr(node.func, 'attr'):
        node_name = node.func.attr
    elif hasattr(node, 'name'):
        node_name = node.name
    else:
        node_name = None
    return node_name


def is_node_call(node):
    return isinstance(node, ast.Call)


def create_new_node(node, candidate, **kwargs):
    if candidate == 'pop':  # then node_name is 'remove'
        return ast.Call(func=ast.Attribute(value=node.args[0], attr=candidate),
                        args=node.args[1:],
                        keywords=node.keywords)
    elif candidate == 'sort':  # then node_name is 'sorted'
        # should get the base node for example a.sort() we should get a
        if len(node.args) > 0:
            return ast.Call(
                func=ast.Attribute(value=node.args[0], attr='sort'), args=node.args[1:],
                keywords=node.keywords)
        else:
            return ast.Call(
                func=ast.Attribute(value=node.args[0], attr='sort'), args=[],
                keywords=node.keywords)
    elif candidate == 'sorted':  # then node_name is 'sort'
        # first arg will be base the second arg will be first arg of node
        base = node.func.value
        # now we should replace the whole base and function call with sorted(base) in ast
        # also we should add the second argument if it exists
        return ast.Call(func=ast.Name(id='sorted'), args=[base] + node.args,
                        keywords=node.keywords)
    elif candidate == 'append':  # then node_name is 'extend'
        # change it to append if the arg is iterable
        if len(node.args) == 1 and isinstance(node.args[0], ITERABLE_TYPES):
            return ast.Call(
                func=ast.Attribute(value=node.args[0], attr=candidate),
                args=node.args[1:], keywords=node.keywords)
        else:
            return node
    elif candidate == 'deepcopy':
        # add "from copy import deepcopy" before, it can't be before "import from __future__"s
        file_ast = kwargs.get('pattern_data').get('file_ast')
        # find the last import from __future__
        last_future_import_index = -1
        for idx, stmt in enumerate(file_ast.body):
            if isinstance(stmt, ast.ImportFrom) and stmt.module == '__future__':
                last_future_import_index = idx

        file_ast.body.insert(last_future_import_index + 1, ast.Import(
            names=[ast.alias(name='copy', asname='mutation_testing_copy')]))
        return ast.Call(func=ast.Attribute(value=ast.Name(id='mutation_testing_copy'), attr='deepcopy'),
                        args=node.args,
                        keywords=node.keywords)
    elif candidate == 'zip_longest':
        file_ast = kwargs.get('pattern_data').get('file_ast')
        # find the last import from __future__
        last_future_import_index = -1
        for idx, stmt in enumerate(file_ast.body):
            if isinstance(stmt, ast.ImportFrom) and stmt.module == '__future__':
                last_future_import_index = idx

        file_ast.body.insert(last_future_import_index + 1, ast.ImportFrom(
            module='itertools', names=[ast.alias(name='zip_longest', asname=None)],
            level=0))
        return ast.Call(func=ast.Attribute(
            value=ast.Name(id='itertools'), attr='zip_longest'), args=node.args,
            keywords=node.keywords)
    else:
        return ast.Call(func=ast.Name(id=candidate), args=node.args,
                        keywords=node.keywords)
