from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1IncidentStatus(str, Enum):
    INCIDENT_STATUS_UNSPECIFIED = "INCIDENT_STATUS_UNSPECIFIED"
    INCIDENT_STATUS_RESOLVED = "INCIDENT_STATUS_RESOLVED"
    INCIDENT_STATUS_UNRESOLVED = "INCIDENT_STATUS_UNRESOLVED"

    __str__ = str.__str__


AkuityOrganizationV1IncidentStatusOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1IncidentStatus | str, open_enum_validator(AkuityOrganizationV1IncidentStatus)
]
