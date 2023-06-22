from .base_operator import BaseOperator


class ForgettingAccessMode(BaseOperator):
    @staticmethod
    def is_pattern(node):
        pass

    @staticmethod
    def mutate(node):
        pass

    def __repr__(self):
        return 'Forgetting Access Mode'
