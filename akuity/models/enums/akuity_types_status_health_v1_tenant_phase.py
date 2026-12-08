from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityTypesStatusHealthV1TenantPhase(str, Enum):
    TENANT_PHASE_UNSPECIFIED = "TENANT_PHASE_UNSPECIFIED"
    TENANT_PHASE_HEALTHY = "TENANT_PHASE_HEALTHY"
    TENANT_PHASE_PROGRESSING = "TENANT_PHASE_PROGRESSING"
    TENANT_PHASE_DEGRADED = "TENANT_PHASE_DEGRADED"
    TENANT_PHASE_UNKNOWN = "TENANT_PHASE_UNKNOWN"

    __str__ = str.__str__


AkuityTypesStatusHealthV1TenantPhaseOrStr: TypeAlias = Annotated[
    AkuityTypesStatusHealthV1TenantPhase | str, open_enum_validator(AkuityTypesStatusHealthV1TenantPhase)
]
