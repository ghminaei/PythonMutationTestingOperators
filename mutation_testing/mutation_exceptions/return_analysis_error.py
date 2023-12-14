from mutation_testing.mutation_exceptions.mutation_exception import MutationException


class ReturnAnalysisError(MutationException):
    def __init__(self, message, errors):
        super().__init__(message, errors)
