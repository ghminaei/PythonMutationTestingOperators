from .missing_conversion_generator_to_list import MissingConversionGeneratorToList
from .missing_conversion_immutable_datatypes import MissingConversionImmutableDatatypes
from .forgetting_access_mode import ForgettingAccessMode
from .forgetting_encoding import ForgettingEncoding
from .accessing_by_brackets import AccessingByBrackets
from .multiple_inheritance import MultipleInheritance
from .change_unpacking_order import ChangeUnpackingOrder
from .deleting_async_keyword import DeletingAsyncKeyword

ALL_OPERATORS = [
    # MissingConversionGeneratorToList,
    MissingConversionImmutableDatatypes,
    # ForgettingAccessMode,
    # ForgettingEncoding,
    # AccessingByBrackets,
    # MultipleInheritance,
    # ChangeUnpackingOrder,
    # DeletingAsyncKeyword,
]
