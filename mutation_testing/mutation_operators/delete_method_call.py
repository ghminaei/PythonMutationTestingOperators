import ast
import inspect

from mutation_testing.mutation_operators import BaseMutationOperator, PatternStatus, HookName
from mutation_testing.mutation_exceptions import OperatorMutateError, MutationException


class DeleteMethodCall(BaseMutationOperator):
    def __init__(self):
        super().__init__(
            hook_name=HookName.READ_ATTRIBUTE,
            static_analysis=False,
            dynamic_analysis=True,
            node_type=ast.Attribute,
        )

    @staticmethod
    def mutate(node, **kwargs):
        try:
            if hasattr(node, "value"):
                return node.value
            raise OperatorMutateError("Node has no attribute 'value'", DeleteMethodCall, node)
        except MutationException as e:
            print(e)
            return node

    @staticmethod
    def _is_dynamic_pattern(attribute_data):
        attr = attribute_data.get("val", None)
        if attr and inspect.ismethod(attr):
            return PatternStatus.DYNAMIC, None
        return PatternStatus.NOT_FOUND, None
