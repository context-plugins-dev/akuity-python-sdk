from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityArgocdV1ClusterCommandFor(str, Enum):
    CLUSTER_COMMAND_FOR_UNSPECIFIED = "CLUSTER_COMMAND_FOR_UNSPECIFIED"
    CLUSTER_COMMAND_FOR_KUBECTL = "CLUSTER_COMMAND_FOR_KUBECTL"
    CLUSTER_COMMAND_FOR_EKS = "CLUSTER_COMMAND_FOR_EKS"
    CLUSTER_COMMAND_FOR_AKUITY_CLI = "CLUSTER_COMMAND_FOR_AKUITY_CLI"

    __str__ = str.__str__


AkuityArgocdV1ClusterCommandForOrStr: TypeAlias = Annotated[
    AkuityArgocdV1ClusterCommandFor | str, open_enum_validator(AkuityArgocdV1ClusterCommandFor)
]
