from subprocess import run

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
