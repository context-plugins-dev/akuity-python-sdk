from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1NodeGroupBy(str, Enum):
    NODE_GROUP_BY_UNSPECIFIED = "NODE_GROUP_BY_UNSPECIFIED"
    NODE_GROUP_BY_CLUSTER = "NODE_GROUP_BY_CLUSTER"
    NODE_GROUP_BY_AVAILABILITY_ZONE = "NODE_GROUP_BY_AVAILABILITY_ZONE"
    NODE_GROUP_BY_REGION = "NODE_GROUP_BY_REGION"
    NODE_GROUP_BY_HOSTNAME = "NODE_GROUP_BY_HOSTNAME"

    __str__ = str.__str__


AkuityOrganizationV1NodeGroupByOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1NodeGroupBy | str, open_enum_validator(AkuityOrganizationV1NodeGroupBy)
]
