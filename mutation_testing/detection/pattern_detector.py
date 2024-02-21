from mutation_testing.detection.pattern import PatternStatus
from mutation_testing.detection.utils import patterns_from_file
from mutation_testing.constants import DYNAMIC_PATTERN_FILENAME


class PatternHandler:

    @staticmethod
    def get_static_patterns(static_analyzer):
        static_patterns = static_analyzer.static_patterns
        return static_patterns

    @staticmethod
    def get_dynamic_patterns(filename=DYNAMIC_PATTERN_FILENAME):
        patterns = patterns_from_file(filename)
        return patterns

    @staticmethod
    def get_categorized_patterns(static_analyzer=None) -> dict:
        patterns = PatternHandler.get_dynamic_patterns()
        static_patterns = []
        if static_analyzer:
            static_patterns = PatternHandler.get_static_patterns(static_analyzer)
        patterns[PatternStatus.STATIC] = static_patterns
        return patterns

    @staticmethod
    def get_patterns(static_analyzer=None):
        patterns = PatternHandler.get_categorized_patterns(static_analyzer)
        static_dynamic_patterns = []
        for pattern_status in patterns.keys():
            if pattern_status == PatternStatus.STATIC or pattern_status == PatternStatus.DYNAMIC:
                static_dynamic_patterns.extend(patterns[pattern_status])
        return static_dynamic_patterns, patterns.get(PatternStatus.EQUIVALENT, [])
