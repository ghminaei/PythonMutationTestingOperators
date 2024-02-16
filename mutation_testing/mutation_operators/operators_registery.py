from enum import Enum

from mutation_testing.mutation_operators.delete_conversion_functions import DeleteConversionFunctions
from mutation_testing.mutation_operators.change_parents_order import ChangeParentsOrder


class MutationOperators(Enum):
    DeleteConversionFunctions = DeleteConversionFunctions
    ChangeParentsOrder = ChangeParentsOrder

    @staticmethod
    def operators():
        return [
            DeleteConversionFunctions,
            ChangeParentsOrder,
        ]
