from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1FillValueUnit(str, Enum):
    FILL_VALUE_UNIT_UNSPECIFIED = "FILL_VALUE_UNIT_UNSPECIFIED"
    FILL_VALUE_UNIT_PERCENTAGE = "FILL_VALUE_UNIT_PERCENTAGE"
    FILL_VALUE_UNIT_COUNT = "FILL_VALUE_UNIT_COUNT"

    __str__ = str.__str__


AkuityOrganizationV1FillValueUnitOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1FillValueUnit | str, open_enum_validator(AkuityOrganizationV1FillValueUnit)
]
