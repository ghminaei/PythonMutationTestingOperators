import os
import coverage
import json


def generate_coverage_report(test_dir):
    # Set up coverage
    cov = coverage.Coverage()
    cov.start()

    # Run tests
    os.system(f"pytest")
    cov.stop()
    cov.save()

    cov_data = cov.get_data()
    report = cov_data.measured_files()

    # Generate coverage report
    # report_dict = cov.report(show_missing=True)

    return report


def count_lines_of_code(directories):
    total_lines = 0
    for directory in directories:
        total_lines += count_lines_of_code_in_directory(directory)

    return total_lines


def count_lines_of_code_in_directory(directory):
    tl = 0
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith('.py'):
                with open(os.path.join(root, file), 'r', encoding='utf-8') as f:
                    tl += sum(1 for line in f)
    return tl


def count_classes_and_defs(directories):
    total_classes = 0
    total_functions = 0
    for directory in directories:
        new_tc, new_tf = count_classes_and_defs_directory(directory)
        total_classes += new_tc
        total_functions += new_tf
    return total_classes, total_functions


def count_classes_and_defs_directory(directory):
    tc = 0
    tf = 0
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith('.py'):
                with open(os.path.join(root, file), 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                    for line in lines:
                        if line.strip().startswith("class "):
                            tc += 1
                        elif line.strip().startswith("def "):
                            tf += 1
    return tc, tf


def generate_pre_report(root_dir, main_src_dirs, test_dir):
    coverage_report = generate_coverage_report(test_dir)

    loc = count_lines_of_code(main_src_dirs)
    classes, functions = count_classes_and_defs(main_src_dirs)

    report = {
        "project_stats": {
            "coverage_report": coverage_report,
            "lines_of_code": loc,
            "number_of_classes": classes,
            "number_of_function_definitions": functions
        }
    }

    with open("pre_report.json", "w") as f:
        json.dump(report, f)

    print("Report generated and saved to 'report.json'.")
    return report
