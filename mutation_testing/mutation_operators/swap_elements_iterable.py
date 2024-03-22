import ast

from mutation_testing.mutation_operators import BaseMutationOperator, PatternStatus

ITERABLE_TYPES = (ast.List, ast.Tuple, ast.Set, ast.Dict)


class SwapElementsIterable(BaseMutationOperator):
    def __init__(self):
        super().__init__(
            static_analysis=True,
            dynamic_analysis=False,
        )

    @staticmethod
    def _is_static_pattern(node):
        if isinstance(node, ITERABLE_TYPES):
            if hasattr(node, 'elts'):
                if len(node.elts) > 1:
                    return PatternStatus.STATIC
            elif hasattr(node, 'keys') and hasattr(node, 'values'):
                if len(node.keys) > 1 and len(node.values) > 1:
                    return PatternStatus.STATIC
            else:
                print('Error: Unknown iterable type')
                return PatternStatus.NOT_FOUND
        return PatternStatus.NOT_FOUND

    @staticmethod
    def mutate(node, **kwargs):
        if isinstance(node, ast.Dict):
            node.keys[0], node.keys[1] = node.keys[1], node.keys[0]
            node.values[0], node.values[1] = node.values[1], node.values[0]
            return node
        node.elts[0], node.elts[1] = node.elts[1], node.elts[0]
        return node
