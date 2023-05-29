import logging
from typing import List, Any, Callable, Tuple, Dict

from dynapyt.analyses.BaseAnalysis import BaseAnalysis


# from .BaseAnalysis import BaseAnalysis

# To work, this file should be in Analysis directory of Dynapyt:
# todo: change dynapyt so it can be anywhere
class ListOfRangeAnalysis(BaseAnalysis):
    def __init__(self):
        super().__init__()
        root_logger = logging.getLogger()
        root_logger.setLevel(logging.INFO)
        handler = logging.FileHandler('output.log', 'w', 'utf-8')
        handler.setFormatter(logging.Formatter('%(message)s'))
        root_logger.addHandler(handler)

    def _list(self, dyn_ast: str, iid: int, value: List):
        self.log(iid, 'List', value)
        if isinstance(value[0], map):
            return value[0]

    def post_call(self, dyn_ast: str, iid: int, result: Any, call: Callable, pos_args: Tuple, kw_args: Dict) -> Any:
        try:
            if issubclass(call, list):
                if isinstance(pos_args[0], map):
                    return pos_args[0]
        except:
            pass
        self.log(iid, 'After function call')

    def log(self, iid: int, *args, **kwargs):
        res = ''
        for arg in args:
            if 'danger_of_recursion' in kwargs:
                res += ' ' + str(hex(id(arg)))
            else:
                res += ' ' + str(arg)
        logging.info(str(iid) + ': ' + res[:80])
