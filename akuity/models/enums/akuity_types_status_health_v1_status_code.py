from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityTypesStatusHealthV1StatusCode(str, Enum):
    STATUS_CODE_UNSPECIFIED = "STATUS_CODE_UNSPECIFIED"
    STATUS_CODE_HEALTHY = "STATUS_CODE_HEALTHY"
    STATUS_CODE_PROGRESSING = "STATUS_CODE_PROGRESSING"
    STATUS_CODE_DEGRADED = "STATUS_CODE_DEGRADED"
    STATUS_CODE_UNKNOWN = "STATUS_CODE_UNKNOWN"

    __str__ = str.__str__


AkuityTypesStatusHealthV1StatusCodeOrStr: TypeAlias = Annotated[
    AkuityTypesStatusHealthV1StatusCode | str, open_enum_validator(AkuityTypesStatusHealthV1StatusCode)
]
