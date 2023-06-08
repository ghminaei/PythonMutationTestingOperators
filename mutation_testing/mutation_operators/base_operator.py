import ast


class BaseOperator:
    @staticmethod
    def is_pattern(node):
        raise NotImplementedError()

    @staticmethod
    def mutate(node):
        raise NotImplementedError()
