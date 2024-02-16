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
    def is_pattern(data):
        return SwapElementsIterable._is_static_pattern(data)

    @staticmethod
    def _is_static_pattern(node):
        if isinstance(node, ITERABLE_TYPES):
            if len(node.elts) > 1:
                return PatternStatus.STATIC
        return PatternStatus.NOT_FOUND

    @staticmethod
    def mutate(node):
        node.elts[0], node.elts[1] = node.elts[1], node.elts[0]
        return node
