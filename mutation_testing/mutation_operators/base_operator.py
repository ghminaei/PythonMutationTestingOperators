class BaseOperator:
    is_only_static = True
    hook_name = None

    @staticmethod
    def is_pattern(node):
        raise NotImplementedError()

    @staticmethod
    def mutate(node):
        raise NotImplementedError()

    @staticmethod
    def is_dynamic_pattern(call_data):
        pass

    @staticmethod
    def is_equivalent_pattern(call_data):
        pass

    @staticmethod
    def get_operator_name():
        raise NotImplementedError()

    @staticmethod
    def get_needed_node_type():
        pass

    @staticmethod
    def get_needed_node_type_name():
        pass
