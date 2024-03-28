from enum import Enum

from mutation_testing.config import ConfigManager


class PatternStatus(Enum):
    STATIC = 'STATIC'
    DYNAMIC = 'DYNAMIC'
    EQUIVALENT = 'EQUIVALENT'
    NOT_FOUND = 'NOT_FOUND'
    UNCOVERED = 'UNCOVERED'


class HookName(Enum):
    POST_CALL = 'post_call'
    READ_ATTRIBUTE = 'read_attribute'
    CONDITION = 'condition'  # FIXME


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

    def _handle_get_dynamic_pattern(self, data):
        dynamic_result = self._is_dynamic_pattern(data)
        # dynamic result can be a tuple of (PatternStatus, additional_data) or just PatternStatus
        if isinstance(dynamic_result, tuple) and len(dynamic_result) == 2:
            result = dynamic_result
        else:
            result = (dynamic_result, None)
        # equivalency check
        if result[0] == PatternStatus.EQUIVALENT and not self._get_config().equivalency_check:
            result = (PatternStatus.DYNAMIC, result[1])
        return result

    def get_pattern_status(self, data):
        if self.dynamic_analysis:
            return self._handle_get_dynamic_pattern(data)
        elif self.static_analysis:
            static_result = self._is_static_pattern(data)
            if isinstance(static_result, tuple) and len(static_result) == 2:
                return static_result
            else:
                return static_result, None
        return PatternStatus.NOT_FOUND

    @staticmethod
    def mutate(node, **kwargs):
        pass

    @staticmethod
    def _is_static_pattern(node) -> PatternStatus:
        pass

    @staticmethod
    def _is_dynamic_pattern(dynamic_data):
        pass

    @staticmethod
    def _is_equivalent_pattern(*args, **kwargs) -> PatternStatus:
        pass

    @staticmethod
    def _get_config():
        return ConfigManager.get_config()

    def __repr__(self) -> str:
        return f'{self.__class__.__name__}'

    def __str__(self):
        return self.__repr__()
