from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_cluster import AkuityArgocdV1Cluster, AkuityArgocdV1ClusterDict


class AkuityArgocdV1ListInstanceClustersResponse(SdkBaseModel):
    clusters: Optional[list[AkuityArgocdV1Cluster]] = UNSET
    total_count: Optional[str] = Field(default=UNSET, alias="totalCount")


class AkuityArgocdV1ListInstanceClustersResponseDict(TypedDict):
    clusters: NotRequired[list[AkuityArgocdV1ClusterDict]]
    total_count: NotRequired[str]
