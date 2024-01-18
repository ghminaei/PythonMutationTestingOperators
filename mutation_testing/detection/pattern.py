import json


class PatternLocation:
    def __init__(
            self,
            filename=None,
            start_line=None,
            start_col=None,
            end_line=None,
            end_col=None,
            node_name=None
    ):
        self.filename = filename
        self.start_line = start_line
        self.start_col = start_col
        self.end_line = end_line
        self.end_col = end_col
        self.node_name = node_name

    def serialize_to_dict(self):
        return {
            "filename": self.filename,
            "start_line": self.start_line,
            "start_col": self.start_col,
            "end_line": self.end_line,
            "end_col": self.end_col,
            "node_name": self.node_name
        }

    def __eq__(self, other):
        return (
            self.filename == other.filename and
            int(self.start_line) == int(other.start_line) and
            int(self.start_col) == int(other.start_col) and
            int(self.end_line) == int(other.end_line) and
            int(self.end_col) == int(other.end_col) and
            self.node_name == other.node_name
        )

    def get_unique_value(self):
        return (
            self.filename,
            int(self.start_line) if self.start_line else None,
            int(self.start_col) if self.start_col else None,
            int(self.end_line) if self.end_line else None,
            int(self.end_col) if self.end_col else None,
            self.node_name
        )


class Pattern:
    def __init__(self, node, operator, is_equivalent=None):
        self.operator = operator
        self.operator_name = operator.get_operator_name()
        self.node = node
        self.pattern_location = PatternLocation()
        self.is_equivalent = is_equivalent

    def serialize_to_json(self):
        pattern_dict = {
            "operator_name": self.operator_name,
            "pattern_location": self.pattern_location.serialize_to_dict()
        }
        return json.dumps(pattern_dict, indent=2)

    def __eq__(self, other):
        return (
            self.operator_name == other.operator_name and
            self.pattern_location == other.pattern_location
        )


class StaticPattern(Pattern):
    def __init__(self, node, operator, filename, is_only_static=True):
        super().__init__(node, operator)
        self.set_pattern_location(filename)
        self.is_only_static = is_only_static

    def set_pattern_location(self, filename):
        self.pattern_location.filename = filename
        self.pattern_location.start_line = self.node.lineno
        self.pattern_location.start_col = self.node.col_offset
        self.pattern_location.end_line = self.node.end_lineno
        self.pattern_location.end_col = self.node.end_col_offset


class DynamicPattern(Pattern):
    def __init__(self, node, operator, pattern_location, is_equivalent=None):
        super().__init__(node, operator, is_equivalent)
        self.pattern_location = pattern_location
