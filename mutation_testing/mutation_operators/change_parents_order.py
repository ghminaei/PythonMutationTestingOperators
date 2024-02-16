import ast
import inspect

from mutation_testing.mutation_operators.base_operator import BaseMutationOperator, PatternStatus, HookName
from mutation_testing.mutation_operators.utils import is_shared_methods_and_fields

from mutation_testing.mutation_exceptions import OperatorIsDynamicError, OperatorMutateError, IsEquivalentError


class ChangeParentsOrder(BaseMutationOperator):
    def __init__(self):
        super().__init__(
            static_analysis=False,
            dynamic_analysis=True,
            node_type=ast.ClassDef,
            hook_name=HookName.POST_CALL,
        )

    @staticmethod
    def is_pattern(data):
        return ChangeParentsOrder._is_dynamic_pattern(data)

    @staticmethod
    def _is_dynamic_pattern(dynamic_data):
        try:
            call = dynamic_data.get("call", None)
            if not inspect.isclass(call):
                return PatternStatus.NOT_FOUND
            parents = getattr(call, '__bases__', None)
            if len(parents) > 1:
                is_shared = is_shared_methods_and_fields(parents)
                if is_shared:
                    return PatternStatus.DYNAMIC
                return PatternStatus.EQUIVALENT
        except Exception as e:
            raise OperatorIsDynamicError(e, str(ChangeParentsOrder), dynamic_data)

    @staticmethod
    def mutate(node):
        try:
            node.bases = node.bases[::-1]  # Reverse the order of base classes
            return node
        except Exception as e:
            raise OperatorMutateError(e, str(ChangeParentsOrder), node)
