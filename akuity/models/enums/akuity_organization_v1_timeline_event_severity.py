from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1TimelineEventSeverity(str, Enum):
    TIMELINE_EVENT_SEVERITY_UNSPECIFIED = "TIMELINE_EVENT_SEVERITY_UNSPECIFIED"
    TIMELINE_EVENT_SEVERITY_INFO = "TIMELINE_EVENT_SEVERITY_INFO"
    TIMELINE_EVENT_SEVERITY_WARNING = "TIMELINE_EVENT_SEVERITY_WARNING"
    TIMELINE_EVENT_SEVERITY_CRITICAL = "TIMELINE_EVENT_SEVERITY_CRITICAL"

    __str__ = str.__str__


AkuityOrganizationV1TimelineEventSeverityOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1TimelineEventSeverity | str, open_enum_validator(AkuityOrganizationV1TimelineEventSeverity)
]
