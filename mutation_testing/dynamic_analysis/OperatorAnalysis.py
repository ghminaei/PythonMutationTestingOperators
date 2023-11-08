from typing import Any, Callable, Dict, Tuple

from dynapyt.analyses.BaseAnalysis import BaseAnalysis

from dynapyt.utils.nodeLocator import get_node_by_location
from dynapyt.instrument.IIDs import Location as DynLocation


class OperatorAnalysis(BaseAnalysis):
    def __init__(self):
        super(OperatorAnalysis, self).__init__()
        self.nodes = []

    def post_call(
            self,
            dyn_ast: str,
            iid: int,
            result: Any,
            call: Callable,
            pos_args: Tuple,
            kw_args: Dict,
    ) -> Any:
        print(call.__name__)
        if call.__name__ == "str":
            if type(pos_args[0]) is not str:
                self.nodes.append((dyn_ast, self.get_node(dyn_ast, iid)))

    def end_execution(self) -> None:
        print(self.nodes)

    def get_node(self, dyn_ast, iid):
        ast, iids = self._get_ast(dyn_ast)
        filename, start_line, start_col, end_line, end_col = iids.iid_to_location[iid]
        location = DynLocation(filename, start_line, start_col, end_line, end_col)
        return get_node_by_location(ast, location)
