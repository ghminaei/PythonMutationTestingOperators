from enum import Enum

from .missing_conversion_generator_to_list import MissingConversionGeneratorToList
from .missing_conversion_immutable_datatypes import MissingConversionImmutableDatatypes
from .forgetting_access_mode import ForgettingAccessMode
from .forgetting_encoding import ForgettingEncoding
from .accessing_by_brackets import AccessingByBrackets
from .multiple_inheritance import MultipleInheritance
from .change_unpacking_order import ChangeUnpackingOrder
from .deleting_async_keyword import DeletingAsyncKeyword

from mutation_testing.mutation_operators.base_operator import BaseMutationOperator
from mutation_testing.mutation_operators.delete_function_argument import DeleteFunctionArgument


class MutationOperators(Enum):
    DeleteFunctionArgument = "Delete Function Argument"

    MissingConversionGeneratorToList = MissingConversionGeneratorToList
    MissingConversionImmutableDatatypes = MissingConversionImmutableDatatypes
    ForgettingAccessMode = ForgettingAccessMode
    ForgettingEncoding = ForgettingEncoding
    AccessingByBrackets = AccessingByBrackets
    MultipleInheritance = MultipleInheritance
    ChangeUnpackingOrder = ChangeUnpackingOrder
    DeletingAsyncKeyword = DeletingAsyncKeyword



# def find_operator_by_name(operator_name, operators=None):
#     if operators is None:
#         operators = ALL_OPERATORS
#     for operator in operators:
#         if operator.get_operator_name() == operator_name:
#             return operator
#     return None
