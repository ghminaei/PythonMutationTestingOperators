import ast

from mutation_testing.mutation_operators import BaseMutationOperator, PatternStatus


class DeleteExpressionsIf(BaseMutationOperator):
    def __init__(self):
        super().__init__(
            static_analysis=False,
            dynamic_analysis=True,
        )

    @staticmethod
    def is_pattern(data):
        return DeleteExpressionsIf._is_static_pattern(data)

    @staticmethod
    def mutate(node):
        if isinstance(node.test, ast.BoolOp):
            node.test.values.pop(0)  # TODO: is it ok to remove the first value
        elif isinstance(node.test, ast.Compare):
            node.test.ops.pop(0)
        return node

    @staticmethod
    def _is_static_pattern(node):
        if isinstance(node, ast.If):
            if isinstance(node.test, ast.BoolOp):
                if len(node.test.values) > 1:
                    return PatternStatus.STATIC
            elif isinstance(node.test, ast.Compare):
                if len(node.test.ops) > 1:
                    return PatternStatus.STATIC
        return PatternStatus.NOT_FOUND
