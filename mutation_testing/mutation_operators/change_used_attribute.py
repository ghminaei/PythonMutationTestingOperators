import ast

from mutation_testing.mutation_operators import BaseMutationOperator, PatternStatus, HookName
from mutation_testing.mutation_exceptions import OperatorMutateError

CANDIDATE_ATTR_KW = "candidate_attr"


class ChangeUsedAttribute(BaseMutationOperator):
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
            additional_data = kwargs.get("additional_data", {})
            candidate_attr = additional_data.get(CANDIDATE_ATTR_KW, None)
            if candidate_attr:
                node.attr = candidate_attr
            else:
                raise OperatorMutateError("No candidate attribute found", ChangeUsedAttribute, node)
        except BaseMutationOperator as e:
            print(e)
            return node

    @staticmethod
    def _is_dynamic_pattern(attribute_data):
        base = attribute_data.get("base", None)
        attr_name = attribute_data.get("attr", None)
        attrs = vars(base)
        if len(attrs) > 1:
            # get another attribute
            candidate_attr = None
            for attr in attrs:
                if attr != attr_name:
                    candidate_attr = getattr(base, attr)
                    break
            return PatternStatus.DYNAMIC, {CANDIDATE_ATTR_KW: candidate_attr}
        return PatternStatus.EQUIVALENT, None
