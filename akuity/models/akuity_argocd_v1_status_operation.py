from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_cluster_addon_status_operation import (
    AkuityArgocdV1ClusterAddonStatusOperation,
    AkuityArgocdV1ClusterAddonStatusOperationDict,
)
from .akuity_argocd_v1_cluster_selector import AkuityArgocdV1ClusterSelector, AkuityArgocdV1ClusterSelectorDict


class AkuityArgocdV1StatusOperation(SdkBaseModel):
    cluster_addon_status_operation: Optional[AkuityArgocdV1ClusterAddonStatusOperation] = Field(
        default=UNSET, alias="clusterAddonStatusOperation"
    )
    cluster_selector: Optional[AkuityArgocdV1ClusterSelector] = Field(default=UNSET, alias="clusterSelector")


class AkuityArgocdV1StatusOperationDict(TypedDict):
    cluster_addon_status_operation: NotRequired[AkuityArgocdV1ClusterAddonStatusOperationDict]
    cluster_selector: NotRequired[AkuityArgocdV1ClusterSelectorDict]
