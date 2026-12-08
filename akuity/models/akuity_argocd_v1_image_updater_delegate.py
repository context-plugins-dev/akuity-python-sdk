from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_managed_cluster import AkuityArgocdV1ManagedCluster, AkuityArgocdV1ManagedClusterDict


class AkuityArgocdV1ImageUpdaterDelegate(SdkBaseModel):
    control_plane: Optional[bool] = Field(default=UNSET, alias="controlPlane")
    managed_cluster: Optional[AkuityArgocdV1ManagedCluster] = Field(default=UNSET, alias="managedCluster")


class AkuityArgocdV1ImageUpdaterDelegateDict(TypedDict):
    control_plane: NotRequired[bool]
    managed_cluster: NotRequired[AkuityArgocdV1ManagedClusterDict]
