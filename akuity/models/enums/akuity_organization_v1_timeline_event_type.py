from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1TimelineEventType(str, Enum):
    TIMELINE_EVENT_TYPE_UNSPECIFIED = "TIMELINE_EVENT_TYPE_UNSPECIFIED"
    TIMELINE_EVENT_TYPE_AUDIT_LOG = "TIMELINE_EVENT_TYPE_AUDIT_LOG"
    TIMELINE_EVENT_TYPE_SYNC_OPERATION = "TIMELINE_EVENT_TYPE_SYNC_OPERATION"
    TIMELINE_EVENT_TYPE_HEALTH_CHANGED = "TIMELINE_EVENT_TYPE_HEALTH_CHANGED"
    TIMELINE_EVENT_TYPE_SPEC_CHANGED = "TIMELINE_EVENT_TYPE_SPEC_CHANGED"
    TIMELINE_EVENT_TYPE_NODE = "TIMELINE_EVENT_TYPE_NODE"
    TIMELINE_EVENT_TYPE_KARGO_PROMOTION = "TIMELINE_EVENT_TYPE_KARGO_PROMOTION"

    __str__ = str.__str__


AkuityOrganizationV1TimelineEventTypeOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1TimelineEventType | str, open_enum_validator(AkuityOrganizationV1TimelineEventType)
]
