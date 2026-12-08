from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.akuity_argocd_v1_direct_cluster_type import AkuityArgocdV1DirectClusterTypeOrStr


class AkuityArgocdV1DirectClusterSpec(SdkBaseModel):
    ca_data: Optional[str] = Field(default=UNSET, alias="caData")
    cluster_type: Optional[AkuityArgocdV1DirectClusterTypeOrStr] = Field(default=UNSET, alias="clusterType")
    kargo_instance_id: Optional[str] = Field(default=UNSET, alias="kargoInstanceId")
    organization: Optional[str] = UNSET
    server: Optional[str] = UNSET
    token: Optional[str] = UNSET


class AkuityArgocdV1DirectClusterSpecDict(TypedDict):
    ca_data: NotRequired[str]
    cluster_type: NotRequired[AkuityArgocdV1DirectClusterTypeOrStr]
    kargo_instance_id: NotRequired[str]
    organization: NotRequired[str]
    server: NotRequired[str]
    token: NotRequired[str]
