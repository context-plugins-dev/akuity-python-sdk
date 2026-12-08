from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1ScheduledTaskStatus(str, Enum):
    SCHEDULED_TASK_STATUS_UNSPECIFIED = "SCHEDULED_TASK_STATUS_UNSPECIFIED"
    SCHEDULED_TASK_STATUS_ACTIVE = "SCHEDULED_TASK_STATUS_ACTIVE"
    SCHEDULED_TASK_STATUS_SUSPENDED = "SCHEDULED_TASK_STATUS_SUSPENDED"

    __str__ = str.__str__


AkuityOrganizationV1ScheduledTaskStatusOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1ScheduledTaskStatus | str, open_enum_validator(AkuityOrganizationV1ScheduledTaskStatus)
]
