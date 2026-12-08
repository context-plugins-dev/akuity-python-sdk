from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1PodGroupBy(str, Enum):
    POD_GROUP_BY_UNSPECIFIED = "POD_GROUP_BY_UNSPECIFIED"
    POD_GROUP_BY_CLUSTER = "POD_GROUP_BY_CLUSTER"
    POD_GROUP_BY_AVAILABILITY_ZONE = "POD_GROUP_BY_AVAILABILITY_ZONE"
    POD_GROUP_BY_REGION = "POD_GROUP_BY_REGION"
    POD_GROUP_BY_NODE = "POD_GROUP_BY_NODE"

    __str__ = str.__str__


AkuityOrganizationV1PodGroupByOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1PodGroupBy | str, open_enum_validator(AkuityOrganizationV1PodGroupBy)
]
