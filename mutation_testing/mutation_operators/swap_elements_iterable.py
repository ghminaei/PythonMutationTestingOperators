import ast
from copy import deepcopy
import random

from mutation_testing.mutation_operators import BaseMutationOperator, PatternStatus

ITERABLE_TYPES = (ast.List, ast.Tuple, ast.Dict)


class SwapElementsIterable(BaseMutationOperator):
    def __init__(self):
        super().__init__(
            static_analysis=True,
            dynamic_analysis=False,
        )

    @staticmethod
    def _is_static_pattern(node):
        if isinstance(node, ITERABLE_TYPES):
            if SwapElementsIterable._is_equivalent(node):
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
    def _is_equivalent(node):
        """
        Examples:
            - "a in [el1, el2]" is equivalent to "a in [el2, el1]"
            - "except (KeyError, ValueError)" is equivalent to "except (ValueError, KeyError)"
            - "isinstance(a, (int, str))" is equivalent to "isinstance(a, (str, int))"
        """
        if hasattr(node, 'parent'):
            if isinstance(node.parent, ast.Compare):
                operator = node.parent.ops[0]
                if isinstance(operator, (ast.In, ast.NotIn)):
                    return True
            if isinstance(node.parent, ast.ExceptHandler):
                if node.parent.type is node:
                    return True
            if isinstance(node.parent, ast.Call):
                try:
                    parent_name = node.parent.func.id if hasattr(node.parent.func, 'id') else node.parent.func.attr
                except Exception as e:
                    print(e)
                    return False
                if parent_name == 'isinstance':
                    return True
        return False

    @staticmethod
    def mutate(node, **kwargs):
        mutated_node = deepcopy(node)
        if isinstance(mutated_node, ast.Dict):
            idx1 = random.randint(0, len(mutated_node.keys) - 1)
            while True:
                idx2 = random.randint(0, len(mutated_node.keys) - 1)
                if idx1 != idx2:
                    break

            mutated_node.keys[idx1], mutated_node.keys[idx2] = mutated_node.keys[idx2], mutated_node.keys[idx1]
            mutated_node.values[idx1], mutated_node.values[idx2] = mutated_node.values[idx2], mutated_node.values[idx1]
            return mutated_node

        idx1 = random.randint(0, len(mutated_node.elts) - 1)
        while True:
            idx2 = random.randint(0, len(mutated_node.elts) - 1)
            if idx1 != idx2:
                break
        mutated_node.elts[idx1], mutated_node.elts[idx2] = mutated_node.elts[idx2], mutated_node.elts[idx1]
        return mutated_node
