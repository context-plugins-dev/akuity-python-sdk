from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityTypesStatusReconciliationV1StatusCode(str, Enum):
    STATUS_CODE_UNSPECIFIED = "STATUS_CODE_UNSPECIFIED"
    STATUS_CODE_SUCCESSFUL = "STATUS_CODE_SUCCESSFUL"
    STATUS_CODE_PROGRESSING = "STATUS_CODE_PROGRESSING"
    STATUS_CODE_FAILED = "STATUS_CODE_FAILED"

    __str__ = str.__str__


AkuityTypesStatusReconciliationV1StatusCodeOrStr: TypeAlias = Annotated[
    AkuityTypesStatusReconciliationV1StatusCode | str, open_enum_validator(AkuityTypesStatusReconciliationV1StatusCode)
]
