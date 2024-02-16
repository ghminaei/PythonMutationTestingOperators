from enum import Enum


class PatternStatus(Enum):
    STATIC = 'STATIC'
    DYNAMIC = 'DYNAMIC'
    EQUIVALENT = 'EQUIVALENT'
    NOT_FOUND = 'NOT_FOUND'


class HookName(Enum):
    POST_CALL = 1


class BaseMutationOperator:
    def __init__(
            self,
            hook_name: HookName = None,
            static_analysis: bool = False,
            dynamic_analysis: bool = False,
            node_type=None,
            node_name: str = None,
    ) -> None:
        self.hook_name = hook_name
        self.static_analysis = static_analysis
        self.dynamic_analysis = dynamic_analysis
        self.node_type = node_type
        self.node_name = node_name

        if dynamic_analysis and not hook_name:
            raise ValueError('hook_name must be set if dynamic_analysis is True')

    @staticmethod
    def is_pattern(data) -> PatternStatus:
        pass

    @staticmethod
    def mutate(node):
        pass

    @staticmethod
    def _is_static_pattern(node) -> PatternStatus:
        pass

    @staticmethod
    def _is_dynamic_pattern(dynamic_data) -> PatternStatus:
        pass

    @staticmethod
    def _is_equivalent_pattern(*args, **kwargs) -> PatternStatus:
        pass

    def __repr__(self) -> str:
        return f'{self.__class__.__name__}'

    def __str__(self):
        self.__repr__()
