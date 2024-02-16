import json
import libcst

from dynapyt.utils.nodeLocator import get_node_by_location
from dynapyt.instrument.IIDs import Location as DynLocation

from mutation_testing.detection.pattern import PatternLocation, Pattern, PatternType
from mutation_testing.mutation_operators import MutationOperators
from mutation_testing.detection.node_finder import get_ast_node_by_location, get_ast_node_by_name


def store_patterns_to_file(pattern_list, filename):
    patterns_data = []

    for pattern in pattern_list:
        dynamic_pattern_data = json.loads(pattern.serialize_to_json())
        patterns_data.append(dynamic_pattern_data)

    try:
        with open(filename, 'r') as file:
            existing_pattern = json.loads(file.read())
    except FileNotFoundError:
        existing_pattern = []

    existing_pattern.extend(patterns_data)

    with open(filename, 'w+') as file:
        json.dump(existing_pattern, file, indent=2)


def read_dynamic_pattern(pattern_data):
    pattern_location_data = pattern_data.get("pattern_location", {})
    pattern_location = PatternLocation(
        filename=pattern_location_data.get("filename"),
        start_line=pattern_location_data.get("start_line"),
        start_col=pattern_location_data.get("start_col"),
        end_line=pattern_location_data.get("end_line"),
        end_col=pattern_location_data.get("end_col")
    )

    operator_name = pattern_data.get("operator_name")
    operator = MutationOperators[operator_name].value
    if operator is MutationOperators.ChangeParentsOrder:
        node_name = pattern_location_data.get("node_name")
        node = get_ast_node_by_name(
            node_name,
            pattern_location.filename,
            operator.node_type
        )
        pattern_location.start_line = node.lineno
        pattern_location.start_col = node.col_offset
        pattern_location.end_line = node.end_lineno
        pattern_location.end_col = node.col_offset
    else:
        node = get_ast_node_by_location(
            pattern_location,
            operator.node_type,
            operator.node_name
        )
    dynamic_pattern = Pattern(
        node=node,
        operator=operator,
        pattern_type=PatternType.DYNAMIC,
        pattern_location=pattern_location
    )

    return dynamic_pattern


def patterns_from_file(filename):
    patterns = {
        PatternType.DYNAMIC: [],
        PatternType.STATIC: [],
        PatternType.EQUIVALENT: []
    }

    try:
        with (open(filename, 'r') as file):
            patterns_data = json.load(file)

            for pattern_data in patterns_data:
                pattern_type = pattern_data.get("pattern_type")
                if pattern_type == PatternType.DYNAMIC or pattern_type == PatternType.EQUIVALENT:
                    pattern = read_dynamic_pattern(pattern_data)

                patterns[pattern_type].append(pattern)

    except FileNotFoundError:
        print(f"File '{filename}' not found. Returning an empty list.")

    return patterns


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
