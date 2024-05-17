import ast
import pathlib
import subprocess

from mutation_testing.detection import PatternHandler
from mutation_testing.running_test_cases import UnittestRunner, PytestRunner
from mutation_testing.mutator import mutate_source_tree
from mutation_testing.utils import revert_source_file, copy_source_file, \
    change_source_file, MutationLogger, get_python_files
from mutation_testing.dyn_run import run_instrumentation, run_analysis, restore_original_files
from mutation_testing.report_generation.html_report_generator import generate_html_report
from mutation_testing.constants import (
    TEST_SCRIPT_TEMPLATE, TEST_SCRIPT_FILE, DEFAULT_TEST_PATTERN, PYTEST, UNITTEST, TEST_PROCESS_MODULE)
from mutation_testing.mutation_exceptions import MutationException
from mutation_testing.static_analysis import StaticAnalyzer
from mutation_testing.config import ConfigManager


class MutationTesting:

    def __init__(
        self, root_directory=None,
        test_file_pattern=DEFAULT_TEST_PATTERN,
        exclude_directories=None,
        include_directories=None,
        exclude_patterns=None,
        test_runner=PYTEST,
        test_root=None,
        test_script=None,
        parallel_level='8'
    ):
        self.root_directory = root_directory
        self.test_file_pattern = test_file_pattern
        self.test_runner = test_runner
        self.exclude_directories = exclude_directories
        self.include_directories = include_directories
        self.exclude_patterns = exclude_patterns
        self.test_root = test_root
        self.test_script = test_script
        if self.exclude_directories is None:
            self.exclude_directories = []
        if include_directories is None:
            self.include_directories = []
        if exclude_patterns is None:
            self.exclude_patterns = []
        self.exclude_directories.append(TEST_SCRIPT_FILE)
        self.logger = MutationLogger()
        self.parallel_level = parallel_level

    def run(self):
        patterns, _, _ = self.get_patterns()
        if ConfigManager.get_config().mutation:
            patterns_per_file = self.get_patterns_per_file(patterns)
            for source_code_path in patterns_per_file.keys():
                self.run_for_current_file(patterns_per_file[source_code_path], source_code_path)
        generate_html_report()

    def get_patterns(self):
        python_files = get_python_files(
            self.root_directory, self.exclude_directories, self.include_directories, self.exclude_patterns)
        covered_lines = self.get_covered_lines_per_file()
        static_analyzer = self.run_static_analysis(python_files)
        self.run_dynamic_analysis(python_files)
        patterns, equivalents, uncovered = PatternHandler.get_patterns(
            static_analyzer=static_analyzer,
            covered_lines=covered_lines
        )
        return patterns, equivalents, uncovered

    @staticmethod
    def get_patterns_per_file(patterns):
        patterns_per_file = {}
        for pattern in patterns:
            if pattern.pattern_location.filename not in patterns_per_file.keys():
                patterns_per_file[pattern.pattern_location.filename] = []
            patterns_per_file[pattern.pattern_location.filename].append(pattern)
        return patterns_per_file

    def run_for_current_file(self, patterns, source_code_path):
        for pattern in patterns:
            current_source_code_ast = self.__initialize_source_code(source_code_path)
            self.mutate_for_current_pattern(current_source_code_ast, pattern, source_code_path)

    def mutate_for_current_pattern(self, current_source_code_ast, pattern, source_code_path):
        copy_source_file(source_code_path)
        new_code, new_node = self.mutate_code(pattern, current_source_code_ast)
        change_source_file(source_code_path, new_code)
        test_result = subprocess.check_output(
            ["python", "-m", TEST_PROCESS_MODULE, self.test_runner, self.test_root, self.test_file_pattern])
        revert_source_file(source_code_path)

        if ConfigManager.get_config().logging:
            self.logger.write_to_csv(
                [str(pattern.operator),
                 source_code_path,
                 pattern.pattern_location.start_line,
                 test_result,
                 ast.unparse(pattern.node),
                 ast.unparse(new_node)
                 ]
            )

    @staticmethod
    def parse_test_result(test_result):
        test_result = test_result.decode("utf-8")
        test_result = test_result.split("&&")
        passed_count = int(test_result[0])
        failed_count = int(test_result[1])
        skipped_count = int(test_result[2])
        failed_names = test_result[3]
        return passed_count, failed_count, skipped_count, failed_names

    def log_results(self, pattern, source_code_path, test_result):
        self.logger.write_to_csv(
            [str(pattern.operator), pattern.pattern_location.start_line, source_code_path,
             test_result[0], test_result[1], test_result[2], test_result[3]])

    @staticmethod
    def __initialize_source_code(source_code_path: str):
        current_source_code = open(source_code_path, 'r').read()
        return ast.parse(current_source_code)

    @staticmethod
    def mutate_code(pattern, current_source_code_ast):
        pattern_data = pattern.pattern_data
        if pattern_data is None:
            pattern_data = {"file_ast": current_source_code_ast}
        try:
            mutated_node = pattern.operator.mutate(pattern.node, pattern_data=pattern_data)
            mutated_tree = mutate_source_tree(
                pattern.node,
                mutated_node,
                current_source_code_ast)
        except MutationException as e:
            return ast.unparse(current_source_code_ast), pattern.node
        return ast.unparse(mutated_tree), mutated_node

    def generate_test_script(self):
        current_path = str(pathlib.Path(__file__).parent.resolve())
        with open(current_path + "/" + TEST_SCRIPT_TEMPLATE, 'r') as f:
            template = f.read()
        script = template.format(
            test_runner_type=self.test_runner,
            test_directory=self.test_root,
            test_file_pattern=self.test_file_pattern
        )

        with open(TEST_SCRIPT_FILE, 'w') as f:
            f.write(script)

    def run_dynamic_analysis(self, python_files):
        try:
            run_instrumentation(python_files)
            self.generate_test_script()
            run_analysis(TEST_SCRIPT_FILE)
        finally:
            restore_original_files(self.root_directory, self.exclude_directories, [TEST_SCRIPT_FILE])

    @staticmethod
    def run_static_analysis(python_files):
        static_analyzer = StaticAnalyzer()
        static_analyzer.analyze(python_files)
        return static_analyzer

    def get_covered_lines_per_file(self):
        test_runner = self.get_test_runner()
        test_runner.calculate_coverage(self.test_root, self.test_file_pattern)
        test_runner.save_coverage_report()
        return test_runner.get_covered_lines()

    def get_test_runner(self):
        if self.test_runner == PYTEST:
            return PytestRunner()
        else:
            return UnittestRunner()

    @staticmethod
    def clean_up():
        import os
        files_to_delete = [
            "dynamic_patterns_list.json",
            "static_patterns_list.json",
            "coverage_report.json",
            "txt_results.txt",
            "dyn_test_script.py",
            "csv_results.csv",
            "mutation_testing_report.html"
        ]

        for file_name in files_to_delete:
            if os.path.exists(file_name):
                os.remove(file_name)
                print(f"Deleted {file_name}")
            else:
                print(f"{file_name} does not exist, skipping deletion.")
