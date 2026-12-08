from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1ContainerType(str, Enum):
    CONTAINER_TYPE_UNSPECIFIED = "CONTAINER_TYPE_UNSPECIFIED"
    CONTAINER_TYPE_CONTAINER = "CONTAINER_TYPE_CONTAINER"
    CONTAINER_TYPE_INIT_CONTAINER = "CONTAINER_TYPE_INIT_CONTAINER"
    CONTAINER_TYPE_SIDECAR_CONTAINER = "CONTAINER_TYPE_SIDECAR_CONTAINER"
    CONTAINER_TYPE_EPHEMERAL_CONTAINER = "CONTAINER_TYPE_EPHEMERAL_CONTAINER"

    __str__ = str.__str__


AkuityOrganizationV1ContainerTypeOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1ContainerType | str, open_enum_validator(AkuityOrganizationV1ContainerType)
]
