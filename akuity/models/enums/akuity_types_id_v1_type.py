from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityTypesIdV1Type(str, Enum):
    UNSPECIFIED = "UNSPECIFIED"
    ID = "ID"
    NAME = "NAME"

    __str__ = str.__str__


AkuityTypesIdV1TypeOrStr: TypeAlias = Annotated[AkuityTypesIdV1Type | str, open_enum_validator(AkuityTypesIdV1Type)]
