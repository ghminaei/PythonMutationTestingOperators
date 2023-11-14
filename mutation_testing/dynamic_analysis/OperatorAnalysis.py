from typing import Any, Callable, Dict, Tuple

from dynapyt.analyses.BaseAnalysis import BaseAnalysis
from dynapyt.utils.nodeLocator import get_node_by_location
from dynapyt.instrument.IIDs import Location as DynLocation

from mutation_testing.detection.pattern import PatternLocation, DynamicPattern
from mutation_testing.detection.utils import store_dynamic_patterns_to_file, DYNAMIC_PATTERN_FILENAME
from mutation_testing.mutation_operators import ALL_OPERATORS


class OperatorAnalysis(BaseAnalysis):
    def __init__(self):
        super(OperatorAnalysis, self).__init__()
        self.dynamic_patterns = []
        self.operators = ALL_OPERATORS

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
        call_data = {
            "dyn_ast": dyn_ast,
            "iid": iid,
            "result": result,
            "call": call,
            "pos_args": pos_args,
            "kw_args": kw_args,
        }
        for operator in self.operators:
            if operator.is_dynamic_pattern(call_data):
                pattern_location, node = self.get_pattern_location_node(dyn_ast, iid)
                self.dynamic_patterns.append(
                    DynamicPattern(node, operator.get_operator_name(), pattern_location)
                )
        return result

    def end_execution(self) -> None:
        print(self.dynamic_patterns)
        store_dynamic_patterns_to_file(self.dynamic_patterns, DYNAMIC_PATTERN_FILENAME)

    def get_pattern_location_node(self, dyn_ast, iid):
        ast, iids = self._get_ast(dyn_ast)
        filename, start_line, start_col, end_line, end_col = iids.iid_to_location[iid]
        location = DynLocation(filename, start_line, start_col, end_line, end_col)
        node = get_node_by_location(ast, location)
        pattern_location = PatternLocation(filename, start_line, start_col, end_line, end_col)
        return pattern_location, node
