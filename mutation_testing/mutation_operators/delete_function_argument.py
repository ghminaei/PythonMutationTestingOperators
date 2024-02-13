from mutation_testing.mutation_operators import BaseMutationOperator


class DeleteFunctionArgument(BaseMutationOperator):
    def __init__(self):
        super().__init__(
            static_analysis=True,
            dynamic_analysis=False,
        )

    @staticmethod
    def is_pattern(data):
        return DeleteFunctionArgument._is_static_pattern(data)

    @staticmethod
    def _is_static_pattern(node):
        return False

    @staticmethod
    def mutate(node):
        return None

