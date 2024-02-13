from mutation_testing.mutation_operators import BaseMutationOperator, PatternStatus


class SwapElementsIterable(BaseMutationOperator):
    hook_name = 'post_call'

    @staticmethod
    def is_dynamic_pattern(call_data):
        call = call_data.get('call', None)
        if call is None:
            return False
        return False

    @staticmethod
    def is_equivalent_pattern(call_data):
        return False

    @staticmethod
    def mutate(node):
        return None

    @staticmethod
    def get_operator_name():
        return 'Delete Elements Iterable'

    @staticmethod
    def get_needed_node_type():
        return None