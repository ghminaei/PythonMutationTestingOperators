import json
from jinja2 import Template
import os
import codecs

from mutation_testing.templates.html_template import HTML_TEMPLATE
from mutation_testing.constants import DYNAMIC_PATTERN_FILENAME, EQUIVALENT_PATTERN_FILENAME, HTML_REPORT_FILENAME


def get_json_data(filename):
    with open(filename, 'r') as file:
        data = file.read()
    return json.loads(data)


def generate_html_report(
        json_file_non_equivalent=DYNAMIC_PATTERN_FILENAME,
        json_file_equivalent=EQUIVALENT_PATTERN_FILENAME,
        html_output_file=HTML_REPORT_FILENAME):
    data_equivalent = get_json_data(json_file_equivalent)
    data_non_equivalent = get_json_data(json_file_non_equivalent)

    template = Template(HTML_TEMPLATE)
    rendered_html = template.render(
        data_non_equivalent=data_non_equivalent,
        data_equivalent=data_equivalent,
        get_code=get_code)
    with open(html_output_file, "w") as html_file:
        html_file.write(rendered_html)
    print(f"HTML file generated: {os.path.abspath(html_output_file)}")


def get_code(filename, start_line):
    with codecs.open(filename, 'r', encoding='utf-8', errors='ignore') as file:
        lines = file.readlines()
        for i in range(len(lines)):
            lines[i] = str(i + 1) + "\t" + lines[i]

        for i in range(len(lines)):
            if i + 1 == start_line:
                lines[i] = "<span style='background-color: #FBF719;'>" + lines[i] + "</span>"

        return ''.join(lines)


# generate_html_report()
