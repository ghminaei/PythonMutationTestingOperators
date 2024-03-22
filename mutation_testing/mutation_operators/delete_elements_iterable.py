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
    def _is_static_pattern(node):
        if isinstance(node, ITERABLE_TYPES):
            if hasattr(node, 'elts'):
                if len(node.elts) > 0:
                    return PatternStatus.STATIC
            elif hasattr(node, 'keys') and hasattr(node, 'values'):
                if len(node.keys) > 0 and len(node.values) > 0:
                    return PatternStatus.STATIC
            else:
                print('Error: Unknown iterable type')
                return PatternStatus.NOT_FOUND
        return PatternStatus.NOT_FOUND

    @staticmethod
    def mutate(node, **kwargs):
        try:
            if isinstance(node, ast.Dict):
                node.keys.pop()
                node.values.pop()
                return node
            node.elts.pop()
            return node
        except Exception as e:
            raise OperatorMutateError(e, DeleteElementsIterable, node)
