import ast
from copy import deepcopy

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
            if node.parent and isinstance(node.parent, ast.Compare):
                operator = node.parent.ops[0]
                if isinstance(operator, ast.In):
                    return PatternStatus.EQUIVALENT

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
        mutated_node = deepcopy(node)
        if isinstance(mutated_node, ast.Dict):
            mutated_node.keys[0], mutated_node.keys[1] = mutated_node.keys[1], mutated_node.keys[0]
            mutated_node.values[0], mutated_node.values[1] = mutated_node.values[1], mutated_node.values[0]
            return mutated_node
        mutated_node.elts[0], mutated_node.elts[1] = mutated_node.elts[1], mutated_node.elts[0]
        return mutated_node
