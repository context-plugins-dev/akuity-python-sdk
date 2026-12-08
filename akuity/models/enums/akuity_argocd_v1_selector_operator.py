from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityArgocdV1SelectorOperator(str, Enum):
    SELECTOR_OPERATOR_UNSPECIFIED = "SELECTOR_OPERATOR_UNSPECIFIED"
    SELECTOR_OPERATOR_IN = "SELECTOR_OPERATOR_IN"
    SELECTOR_OPERATOR_NOT_IN = "SELECTOR_OPERATOR_NOT_IN"

    __str__ = str.__str__


AkuityArgocdV1SelectorOperatorOrStr: TypeAlias = Annotated[
    AkuityArgocdV1SelectorOperator | str, open_enum_validator(AkuityArgocdV1SelectorOperator)
]
