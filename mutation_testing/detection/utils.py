import json

from .pattern import PatternLocation, DynamicPattern

DYNAMIC_PATTERN_FILENAME = "dynamic_patterns_list.json"


def store_dynamic_patterns_to_file(
        dynamic_patterns_list, filename=DYNAMIC_PATTERN_FILENAME):
    dynamic_patterns_data = []

    for dynamic_pattern in dynamic_patterns_list:
        dynamic_pattern_data = json.loads(dynamic_pattern.serialize_to_json())
        dynamic_patterns_data.append(dynamic_pattern_data)

    with open(filename, 'w') as file:
        json.dump(dynamic_patterns_data, file, indent=2)


def load_dynamic_patterns_from_file(filename=DYNAMIC_PATTERN_FILENAME):
    dynamic_patterns_list = []

    try:
        with open(filename, 'r') as file:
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

                dynamic_pattern = DynamicPattern(
                    node=pattern_data.get("node"),
                    operator_name=pattern_data.get("operator_name"),
                    pattern_location=pattern_location
                )

                dynamic_patterns_list.append(dynamic_pattern)

    except FileNotFoundError:
        print(f"File '{filename}' not found. Returning an empty list.")

    return dynamic_patterns_list
