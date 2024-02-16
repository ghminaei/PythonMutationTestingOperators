import ast

from mutation_testing.mutation_operators import BaseMutationOperator, PatternStatus
from mutation_testing.mutation_exceptions import OperatorMutateError

ITERABLE_TYPES = (ast.List, ast.Tuple, ast.Set, ast.Dict)


class DeleteElementsIterable(BaseMutationOperator):
    def __init__(self):
        super().__init__(
            static_analysis=True,
            dynamic_analysis=False,
        )

    @staticmethod
    def is_pattern(data):
        return DeleteElementsIterable._is_static_pattern(data)

    @staticmethod
    def _is_static_pattern(node):
        if isinstance(node, ITERABLE_TYPES):  # TODO: check for for loop and return values
            return PatternStatus.STATIC
        return PatternStatus.NOT_FOUND

    @staticmethod
    def mutate(node):
        try:
            node.elts.pop()
            return node
        except Exception as e:
            raise OperatorMutateError(e, DeleteElementsIterable, node)
