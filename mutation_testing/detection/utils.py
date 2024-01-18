import json
import libcst

from dynapyt.utils.nodeLocator import get_node_by_location
from dynapyt.instrument.IIDs import Location as DynLocation

from .pattern import PatternLocation, DynamicPattern
from mutation_testing.mutation_operators import find_operator_by_name
from mutation_testing.detection.node_finder import get_ast_node_by_location, get_ast_node_by_name
from mutation_testing.constants import DYNAMIC_PATTERN_FILENAME, EQUIVALENT_PATTERN_FILENAME


def store_dynamic_patterns_to_file(
        dynamic_patterns_list, filename=DYNAMIC_PATTERN_FILENAME, equivalent_filename=EQUIVALENT_PATTERN_FILENAME):
    non_equivalent_patterns_data = []
    equivalent_patterns_data = []

    for dynamic_pattern in dynamic_patterns_list:
        dynamic_pattern_data = json.loads(dynamic_pattern.serialize_to_json())
        if dynamic_pattern.is_equivalent:
            equivalent_patterns_data.append(dynamic_pattern_data)
        else:
            non_equivalent_patterns_data.append(dynamic_pattern_data)

    try:
        with open(filename, 'r') as file:
            pre_non_equivalent = json.loads(file.read())
    except FileNotFoundError:
        pre_non_equivalent = []

    try:
        with open(equivalent_filename, 'r') as file:
            pre_equivalent = json.loads(file.read())
    except FileNotFoundError:
        pre_equivalent = []

    pre_equivalent.extend(equivalent_patterns_data)
    pre_non_equivalent.extend(non_equivalent_patterns_data)

    with open(filename, 'w+') as file:
        json.dump(pre_non_equivalent, file, indent=2)
    with open(equivalent_filename, 'w+') as file:
        json.dump(pre_equivalent, file, indent=2)


def load_dynamic_patterns_from_file(filename=DYNAMIC_PATTERN_FILENAME):
    dynamic_patterns_list = []

    try:
        with (open(filename, 'r') as file):
            dynamic_patterns_data = json.load(file)

            for pattern_data in dynamic_patterns_data:
                pattern_location_data = pattern_data.get("pattern_location", {})
                pattern_location = PatternLocation(
                    filename=pattern_location_data.get("filename"),
                    start_line=pattern_location_data.get("start_line"),
                    start_col=pattern_location_data.get("start_col"),
                    end_line=pattern_location_data.get("end_line"),
                    end_col=pattern_location_data.get("end_col")
                )

                operator = find_operator_by_name(pattern_data.get("operator_name"))
                if (operator.get_operator_name() == 'Multiple Inheritance') or (operator.get_operator_name() == 'Deleting Async Keyword'):
                    node_name = pattern_location_data.get("node_name")
                    node = get_ast_node_by_name(
                        node_name,
                        pattern_location.filename,
                        operator.get_needed_node_type()
                    )
                    pattern_location.start_line = node.lineno
                    pattern_location.start_col = node.col_offset
                    pattern_location.end_line = node.end_lineno
                    pattern_location.end_col = node.col_offset
                else:
                    node = get_ast_node_by_location(
                        pattern_location,
                        operator.get_needed_node_type(),
                        operator.get_needed_node_type_name()
                    )
                dynamic_pattern = DynamicPattern(
                    node=node,
                    operator=operator,
                    pattern_location=pattern_location
                )

                dynamic_patterns_list.append(dynamic_pattern)

    except FileNotFoundError:
        print(f"File '{filename}' not found. Returning an empty list.")

    return dynamic_patterns_list


def get_node_from_location(pattern_location):
    with open(pattern_location.filename, 'r') as file:
        source_code = file.read()
    libcst_ast = libcst.parse_module(source_code)
    location = DynLocation(
        pattern_location.filename,
        pattern_location.start_line,
        pattern_location.start_col,
        pattern_location.end_line,
        pattern_location.end_col
    )
    return get_node_by_location(libcst_ast, location)
