from mutation_testing.mutation_exceptions.mutation_exception import MutationException


class PostCallAnalysisError(MutationException):
    def __init__(self, errors, mutation_operator, call_data, node_location):
        message = (f"Post call analysis error for operator {mutation_operator}"
                   f"with data: {call_data}. Node location: {node_location}.")
        super().__init__(message, errors)
        self.mutation_operator = mutation_operator
        self.call_data = call_data
        self.node_location = node_location
