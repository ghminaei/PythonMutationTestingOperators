from typing import Any, Callable, Dict, Tuple
import inspect

from dynapyt.analyses.BaseAnalysis import BaseAnalysis
from dynapyt.utils.nodeLocator import get_node_by_location
from dynapyt.instrument.IIDs import Location as DynLocation

from mutation_testing.detection.pattern import PatternLocation, Pattern, PatternStatus, PatternData
from mutation_testing.detection.utils import store_patterns_to_file
from mutation_testing.constants import DYNAMIC_PATTERN_FILENAME
from mutation_testing.mutation_operators import MutationOperators, HookName
from mutation_testing.mutation_exceptions import PostCallAnalysisError, ReadAttributeAnalysisError, MutationException


class OperatorAnalysis(BaseAnalysis):
    def __init__(self, output_dir=None):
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
        # not instrumenting __repr__ and __str__ methods to prevent infinite recursion
        name = getattr(call, '__name__', None)
        if name == '__repr__' or name == '__str__':
            return result
        try:
            call_data = {
                "dyn_ast": dyn_ast,
                "iid": iid,
                "result": result,
                "call": call,
                "pos_args": pos_args,
                "kw_args": kw_args,
            }
            for operator in self.operators.get(HookName.POST_CALL, []):
                self.detect_pattern(operator, call_data)

        except MutationException as e:
            loc, _ = self.get_pattern_location_node(dyn_ast, iid)
            post_call_analysis_error = PostCallAnalysisError(e, operator, call_data, loc.serialize_to_dict())
            print(post_call_analysis_error)

        return result

    def read_attribute(
            self,
            dyn_ast: str,
            iid: int,
            base: Any,
            name: str,
            val: Any
    ) -> Any:
        try:
            attribute_data = {
                "dyn_ast": dyn_ast,
                "iid": iid,
                "base": base,
                "name": name,
                "val": val,
            }
            for operator in self.operators.get(HookName.READ_ATTRIBUTE, []):
                self.detect_pattern(operator, attribute_data)

        except MutationException as e:
            loc, _ = self.get_pattern_location_node(dyn_ast, iid)
            read_attribute_analysis_error = ReadAttributeAnalysisError(
                e, operator, attribute_data, loc.serialize_to_dict())
            print(read_attribute_analysis_error)

        return val

    def detect_pattern(self, operator, dynamic_data):
        dyn_ast = dynamic_data.get('dyn_ast')
        iid = dynamic_data.get('iid')
        pattern_status, additional_data = operator.get_pattern_status(dynamic_data)
        if pattern_status == PatternStatus.DYNAMIC or pattern_status == PatternStatus.EQUIVALENT:
            if isinstance(operator, MutationOperators.ChangeParentsOrder.value):

                call_class = dynamic_data.get("call")
                file_name = inspect.getfile(call_class)
                class_name = call_class.__name__
                pattern_location = PatternLocation(filename=file_name, node_name=class_name)
                node = call_class
            else:
                pattern_location, node = self.get_pattern_location_node(dyn_ast, iid)
            if (pattern_location.get_unique_value(), pattern_status) in self.unique_location_types:
                return
            if additional_data:
                pattern_data = PatternData(dynamic_data=additional_data)
            else:
                pattern_data = None

            self.unique_location_types.add((pattern_location.get_unique_value(), pattern_status))
            self.dynamic_patterns.append(
                Pattern(node, operator, PatternStatus.DYNAMIC, pattern_location, pattern_data)
            )

    def end_execution(self) -> None:
        store_patterns_to_file(self.dynamic_patterns, DYNAMIC_PATTERN_FILENAME)

    def get_pattern_location_node(self, dyn_ast, iid):
        ast, iids = self._get_ast(dyn_ast)
        filename_orig, start_line, start_col, end_line, end_col = iids.iid_to_location[iid]
        location = DynLocation(filename_orig, start_line, start_col, end_line, end_col)
        node = get_node_by_location(ast, location)
        filename = filename_orig[:-len(".orig")]
        pattern_location = PatternLocation(filename, start_line, start_col, end_line, end_col)
        return pattern_location, node
