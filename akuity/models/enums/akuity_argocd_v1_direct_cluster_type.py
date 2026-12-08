from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityArgocdV1DirectClusterType(str, Enum):
    DIRECT_CLUSTER_TYPE_UPBOUND = "DIRECT_CLUSTER_TYPE_UPBOUND"
    DIRECT_CLUSTER_TYPE_KARGO = "DIRECT_CLUSTER_TYPE_KARGO"

    __str__ = str.__str__


AkuityArgocdV1DirectClusterTypeOrStr: TypeAlias = Annotated[
    AkuityArgocdV1DirectClusterType | str, open_enum_validator(AkuityArgocdV1DirectClusterType)
]
