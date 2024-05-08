import os
import coverage
import json


def generate_coverage_report(root_dir, main_src_dir):
    # Set up coverage
    cov = coverage.Coverage()
    cov.start()

    # Execute your project's code here
    # You might want to run tests or whatever triggers your code to execute

    # Stop coverage measurement
    cov.stop()
    cov.save()

    # Generate coverage report
    report_dict = cov.report(show_missing=True)

    return report_dict


def count_lines_of_code(directory):
    total_lines = 0
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith('.py'):
                with open(os.path.join(root, file), 'r', encoding='utf-8') as f:
                    total_lines += sum(1 for line in f)
    return total_lines


def count_classes_and_functions(directory):
    total_classes = 0
    total_functions = 0
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith('.py'):
                with open(os.path.join(root, file), 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                    for line in lines:
                        if line.strip().startswith("class "):
                            total_classes += 1
                        elif line.strip().startswith("def "):
                            total_functions += 1
    return total_classes, total_functions


def main():
    root_dir = input("Enter the root directory of the project: ")
    main_src_dir = input("Enter the main source directory of the project: ")

    coverage_report = generate_coverage_report(root_dir, main_src_dir)

    loc = count_lines_of_code(main_src_dir)
    classes, functions = count_classes_and_functions(main_src_dir)

    report = {
        "project_stats": {
            "coverage_report": coverage_report,
            "lines_of_code": loc,
            "number_of_classes": classes,
            "number_of_function_definitions": functions
        }
    }

    # Write the report to a JSON file
    with open("report.json", "w") as f:
        json.dump(report, f)

    print("Report generated and saved to 'report.json'.")


if __name__ == "__main__":
    main()
