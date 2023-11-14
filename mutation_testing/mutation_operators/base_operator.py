class BaseOperator:
    @staticmethod
    def is_pattern(node):
        raise NotImplementedError()

    @staticmethod
    def mutate(node):
        raise NotImplementedError()

    @staticmethod
    def is_dynamic_pattern(call_data):
        pass

    def get_operator_name(self):
        raise NotImplementedError()

    def __repr__(self):
        return self.get_operator_name()
