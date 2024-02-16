from typing import Any, Callable, Dict, Tuple
import inspect

from dynapyt.analyses.BaseAnalysis import BaseAnalysis
from dynapyt.utils.nodeLocator import get_node_by_location
from dynapyt.instrument.IIDs import Location as DynLocation

from mutation_testing.detection.pattern import PatternLocation, Pattern, PatternType
from mutation_testing.detection.utils import (
    store_dynamic_patterns_to_file, DYNAMIC_PATTERN_FILENAME, EQUIVALENT_PATTERN_FILENAME)
from mutation_testing.mutation_operators import MutationOperators
from mutation_testing.mutation_exceptions import PostCallAnalysisError, ReturnAnalysisError


class OperatorAnalysis(BaseAnalysis):
    def __init__(self):
        super(OperatorAnalysis, self).__init__()
        self.dynamic_patterns = []
        self.operators = {}

        for operator in MutationOperators.operators():
            if operator.hook_name and operator.hook_name not in self.operators.keys():
                self.operators[operator.hook_name] = []
            if operator.hook_name:
                self.operators[operator.hook_name].append(operator)

        self.unique_location_types = set()

    def post_call(
            self,
            dyn_ast: str,
            iid: int,
            result: Any,
            call: Callable,
            pos_args: Tuple,
            kw_args: Dict,
    ) -> Any:
        try:
            call_data = {
                "dyn_ast": dyn_ast,
                "iid": iid,
                "result": result,
                "call": call,
                "pos_args": pos_args,
                "kw_args": kw_args,
            }
            for operator in self.operators.get('post_call', []):
                self.detect_pattern(operator, call_data)

        except Exception as e:
            loc, _ = self.get_pattern_location_node(dyn_ast, iid)
            post_call_analysis_error = PostCallAnalysisError(e, operator, call_data, loc.serialize_to_dict())
            print(post_call_analysis_error)

        return result

    def _return(
            self,
            dyn_ast: str,
            iid: int,
            function_iid: int,
            function_name: str,
            value: Any
    ) -> Any:
        try:
            dynamic_data = {
                "dyn_ast": dyn_ast,
                "iid": iid,
                "function_iid": function_iid,
                "function_name": function_name,
                "value": value,
            }
            for operator in self.operators.get('_return', []):
                self.detect_pattern(operator, dynamic_data)
            return value
        except Exception as e:
            loc, _ = self.get_pattern_location_node(dyn_ast, iid)
            return_analysis_error = ReturnAnalysisError(e, operator, dynamic_data, loc.serialize_to_dict())
            print(return_analysis_error)
            return value

    def detect_pattern(self, operator, dynamic_data):
        dyn_ast = dynamic_data.get('dyn_ast')
        iid = dynamic_data.get('iid')
        is_non_equivalent_pattern = operator.is_dynamic_pattern(dynamic_data) #FIXME
        is_equivalent_pattern = operator.is_equivalent_pattern(dynamic_data)
        if is_equivalent_pattern or is_non_equivalent_pattern:
            if operator is MutationOperators.ChangeParentsOrder.value:
                call_class = dynamic_data.get("call")
                file_name = inspect.getfile(call_class)
                class_name = call_class.__name__
                pattern_location = PatternLocation(filename=file_name, node_name=class_name)
                node = call_class
            # elif operator.get_operator_name() == 'Deleting Async Keyword':
            #     call_coroutine = dynamic_data.get("call")
            #     file_name = inspect.getfile(call_coroutine)
            #     function_name = call_coroutine.__name__
            #     pattern_location = PatternLocation(filename=file_name, node_name=function_name)
            #     node = call_coroutine
            else:
                pattern_location, node = self.get_pattern_location_node(dyn_ast, iid)
            if (pattern_location.get_unique_value(), is_equivalent_pattern) in self.unique_location_types:
                return
            self.unique_location_types.add((pattern_location.get_unique_value(), is_equivalent_pattern))
            self.dynamic_patterns.append(
                Pattern(node, operator, PatternType.DYNAMIC, pattern_location)
            )

    def end_execution(self) -> None:
        store_dynamic_patterns_to_file(self.dynamic_patterns, DYNAMIC_PATTERN_FILENAME, EQUIVALENT_PATTERN_FILENAME)

    def get_pattern_location_node(self, dyn_ast, iid):
        ast, iids = self._get_ast(dyn_ast)
        filename_orig, start_line, start_col, end_line, end_col = iids.iid_to_location[iid]
        location = DynLocation(filename_orig, start_line, start_col, end_line, end_col)
        node = get_node_by_location(ast, location)
        filename = filename_orig[:-len(".orig")]
        pattern_location = PatternLocation(filename, start_line, start_col, end_line, end_col)
        return pattern_location, node
