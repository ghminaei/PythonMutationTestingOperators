from .base_operator import BaseOperator
from .utils import is_node_type_call

NON_DEFAULT_ACCESS_MODES = ('w', 'a', 'r+', 'w+', 'a+', 'rb', 'wb', 'ab', 'rb+', 'wb+', 'ab+')


class ForgettingAccessMode(BaseOperator):
    @staticmethod
    def is_pattern(node):
        if not is_node_type_call(node, 'open'):
            return False
        if len(node.args) >= 2 and node.args[1].s in NON_DEFAULT_ACCESS_MODES:
            return True
        if len(node.args) < 2 and 'mode' in node.keywords:
            if node.keywords['mode'].s in NON_DEFAULT_ACCESS_MODES:
                return True

    @staticmethod
    def mutate(node):
        pass

    def __repr__(self):
        return 'Forgetting Access Mode'
