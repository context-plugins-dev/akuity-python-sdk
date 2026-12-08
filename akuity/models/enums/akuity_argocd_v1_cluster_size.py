from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityArgocdV1ClusterSize(str, Enum):
    CLUSTER_SIZE_UNSPECIFIED = "CLUSTER_SIZE_UNSPECIFIED"
    CLUSTER_SIZE_SMALL = "CLUSTER_SIZE_SMALL"
    CLUSTER_SIZE_MEDIUM = "CLUSTER_SIZE_MEDIUM"
    CLUSTER_SIZE_LARGE = "CLUSTER_SIZE_LARGE"
    CLUSTER_SIZE_AUTO = "CLUSTER_SIZE_AUTO"

    __str__ = str.__str__


AkuityArgocdV1ClusterSizeOrStr: TypeAlias = Annotated[
    AkuityArgocdV1ClusterSize | str, open_enum_validator(AkuityArgocdV1ClusterSize)
]
