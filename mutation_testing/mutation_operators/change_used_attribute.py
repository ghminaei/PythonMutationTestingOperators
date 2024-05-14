import ast
import inspect

from mutation_testing.mutation_operators import BaseMutationOperator, PatternStatus, HookName
from mutation_testing.mutation_exceptions import OperatorMutateError, MutationException

CANDIDATE_ATTR_KW = "candidate_attr"


class ChangeUsedAttribute(BaseMutationOperator):
    def __init__(self):
        super().__init__(
            hook_name=HookName.READ_ATTRIBUTE,
            static_analysis=False,
            dynamic_analysis=True,
            node_type=ast.Attribute,  # todo:it should be class not attr
        )

    @staticmethod
    def mutate(node, **kwargs):
        try:
            pattern_data = kwargs.get("pattern_data", None)
            if not pattern_data:
                raise OperatorMutateError("No additional data found", ChangeUsedAttribute, node)
            dynamic_data = pattern_data.dynamic_data
            candidate_attr = dynamic_data.get(CANDIDATE_ATTR_KW, None)
            if candidate_attr:
                return ast.Attribute(
                    value=node.value,
                    attr=candidate_attr,
                    ctx=ast.Load()
                )
            else:
                raise OperatorMutateError("No candidate attribute found", ChangeUsedAttribute, node)
        except MutationException as e:
            return node

    @staticmethod
    def _is_dynamic_pattern(attribute_data):
        base = attribute_data.get("base", None)
        attr_name = attribute_data.get("name", None)
        attr = attribute_data.get("val", None)
        if not attr:
            return PatternStatus.NOT_FOUND, None
        if attr and inspect.ismethod(attr):
            return PatternStatus.NOT_FOUND, None
        if attr and callable(attr):
            return PatternStatus.NOT_FOUND, None
        attrs = []
        for f in dir(base):
            if f.startswith('__'):
                continue
            getattr_stat = inspect.getattr_static(base, f, None)
            if not getattr_stat or isinstance(getattr_stat, property):
                continue
            attrs.append(f)
        if len(attrs) > 1:
            # get another attribute
            candidate_attr = None
            for attr in attrs:
                if attr != attr_name:
                    candidate_attr = attr
                    break
            return PatternStatus.DYNAMIC, {CANDIDATE_ATTR_KW: candidate_attr}
        return PatternStatus.EQUIVALENT, None
