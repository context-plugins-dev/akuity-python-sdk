from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_cluster import AkuityArgocdV1Cluster, AkuityArgocdV1ClusterDict


class AkuityArgocdV1UpdateInstanceClusterResponse(SdkBaseModel):
    cluster: Optional[AkuityArgocdV1Cluster] = UNSET


class AkuityArgocdV1UpdateInstanceClusterResponseDict(TypedDict):
    cluster: NotRequired[AkuityArgocdV1ClusterDict]
