from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1HealthStatus(str, Enum):
    HEALTH_STATUS_UNSPECIFIED = "HEALTH_STATUS_UNSPECIFIED"
    HEALTH_STATUS_HEALTHY = "HEALTH_STATUS_HEALTHY"
    HEALTH_STATUS_DEGRADED = "HEALTH_STATUS_DEGRADED"
    HEALTH_STATUS_MISSING = "HEALTH_STATUS_MISSING"
    HEALTH_STATUS_UNKNOWN = "HEALTH_STATUS_UNKNOWN"
    HEALTH_STATUS_PROGRESSING = "HEALTH_STATUS_PROGRESSING"
    HEALTH_STATUS_SUSPENDED = "HEALTH_STATUS_SUSPENDED"

    __str__ = str.__str__


AkuityOrganizationV1HealthStatusOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1HealthStatus | str, open_enum_validator(AkuityOrganizationV1HealthStatus)
]
