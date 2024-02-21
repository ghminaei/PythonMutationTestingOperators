from enum import Enum

from mutation_testing.mutation_operators.delete_conversion_functions import DeleteConversionFunctions
from mutation_testing.mutation_operators.change_parents_order import ChangeParentsOrder
from mutation_testing.mutation_operators.delete_elements_iterable import DeleteElementsIterable
from mutation_testing.mutation_operators.delete_expressions_if import DeleteExpressionsIf
from mutation_testing.mutation_operators.delete_function_argument import DeleteFunctionArgument
from mutation_testing.mutation_operators.swap_elements_iterable import SwapElementsIterable


class MutationOperators(Enum):
    DeleteConversionFunctions = DeleteConversionFunctions
    ChangeParentsOrder = ChangeParentsOrder
    DeleteElementsIterable = DeleteElementsIterable
    DeleteExpressionsIf = DeleteExpressionsIf
    DeleteFunctionArgument = DeleteFunctionArgument
    SwapElementsIterable = SwapElementsIterable

    @staticmethod
    def operators():
        return [
            DeleteConversionFunctions(),
            ChangeParentsOrder(),
            DeleteElementsIterable(),
            DeleteExpressionsIf(),
            DeleteFunctionArgument(),
            SwapElementsIterable()
        ]
