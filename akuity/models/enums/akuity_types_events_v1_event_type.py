from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityTypesEventsV1EventType(str, Enum):
    EVENT_TYPE_UNSPECIFIED = "EVENT_TYPE_UNSPECIFIED"
    EVENT_TYPE_ADDED = "EVENT_TYPE_ADDED"
    EVENT_TYPE_MODIFIED = "EVENT_TYPE_MODIFIED"
    EVENT_TYPE_DELETED = "EVENT_TYPE_DELETED"

    __str__ = str.__str__


AkuityTypesEventsV1EventTypeOrStr: TypeAlias = Annotated[
    AkuityTypesEventsV1EventType | str, open_enum_validator(AkuityTypesEventsV1EventType)
]
