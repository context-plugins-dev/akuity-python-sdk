from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1ContainerStatus(str, Enum):
    CONTAINER_STATUS_UNSPECIFIED = "CONTAINER_STATUS_UNSPECIFIED"
    CONTAINER_STATUS_RUNNING = "CONTAINER_STATUS_RUNNING"
    CONTAINER_STATUS_ERROR = "CONTAINER_STATUS_ERROR"
    CONTAINER_STATUS_COMPLETED = "CONTAINER_STATUS_COMPLETED"
    CONTAINER_STATUS_PENDING = "CONTAINER_STATUS_PENDING"

    __str__ = str.__str__


AkuityOrganizationV1ContainerStatusOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1ContainerStatus | str, open_enum_validator(AkuityOrganizationV1ContainerStatus)
]
