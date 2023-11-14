from subprocess import run
import os

ANALYSIS_PATH = "OperatorAnalysis"
MODULE = "mutation_testing.dynamic_analysis"


def run_instrumentation(file_paths):
    # python -m dynapyt.instrument.instrument --files <path to Python file> --analysis <analysis class full dotted path>
    command = [
        "python",
        "-m",
        "dynapyt.instrument.instrument",
        "--analysis", ANALYSIS_PATH, "--module", MODULE, "--files"]
    command.extend(file_paths)
    run(command)


def run_analysis(test_runner_script_path="dyn_test_helper.py"):
    # python -m dynapyt.run_analysis --entry <entry file (python)> --analysis <analysis class full dotted path>
    analysis_path = "mutation_testing.dynamic_analysis.operator_analysis.OperatorAnalysis"
    run([
        "python",
        "-m",
        "dynapyt.run_analysis",
        "--entry", test_runner_script_path,
        "--analysis", ANALYSIS_PATH, "--module", MODULE])


# def restore_original_files(directory):
#     for root, dirs, files in os.walk(directory):
#         for filename in files:
#             if filename.endswith(".py.orig"):
#                 original_filename = filename[:-len(".orig")]
#                 original_path = os.path.join(root, original_filename)
#                 modified_path = os.path.join(root, filename)
#
#                 # Check if the original file exists before renaming
#                 if os.path.exists(original_path):
#                     os.replace(modified_path, original_path)
#                     print(f"Restored: {original_filename}")


def restore_original_files(directory, excluded_directories=None, excluded_files=None):
    if excluded_directories is None:
        excluded_directories = set()
    if excluded_files is None:
        excluded_files = set()

    for root, dirs, files in os.walk(directory):
        dirs[:] = [d for d in dirs if d not in excluded_directories]
        for filename in files:
            full_path = os.path.join(root, filename)

            if filename.endswith(".py.orig") and filename not in excluded_files:
                original_filename = filename[:-len(".orig")]
                original_path = os.path.join(root, original_filename)

                if os.path.exists(original_path):
                    os.replace(full_path, original_path)
                    print(f"Restored: {original_filename}")

            elif filename.endswith("-dynapyt.json") and filename not in excluded_files:
                os.remove(full_path)
                print(f"Deleted: {filename}")
