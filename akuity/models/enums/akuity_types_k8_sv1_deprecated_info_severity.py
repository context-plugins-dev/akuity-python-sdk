from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityTypesK8SV1DeprecatedInfoSeverity(str, Enum):
    DEPRECATED_INFO_SEVERITY_UNSPECIFIED = "DEPRECATED_INFO_SEVERITY_UNSPECIFIED"
    DEPRECATED_INFO_SEVERITY_LOW = "DEPRECATED_INFO_SEVERITY_LOW"
    DEPRECATED_INFO_SEVERITY_MEDIUM = "DEPRECATED_INFO_SEVERITY_MEDIUM"
    DEPRECATED_INFO_SEVERITY_HIGH = "DEPRECATED_INFO_SEVERITY_HIGH"
    DEPRECATED_INFO_SEVERITY_CRITICAL = "DEPRECATED_INFO_SEVERITY_CRITICAL"

    __str__ = str.__str__


AkuityTypesK8SV1DeprecatedInfoSeverityOrStr: TypeAlias = Annotated[
    AkuityTypesK8SV1DeprecatedInfoSeverity | str, open_enum_validator(AkuityTypesK8SV1DeprecatedInfoSeverity)
]
