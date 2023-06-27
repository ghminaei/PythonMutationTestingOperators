from .missing_conversion_generator_to_list import MissingConversionGeneratorToList
from .missing_conversion_immutable_datatypes import MissingConversionImmutableDatatypes
from .forgetting_access_mode import ForgettingAccessMode

ALL_OPERATORS = [
    MissingConversionGeneratorToList,
    MissingConversionImmutableDatatypes,
    ForgettingAccessMode,
]
