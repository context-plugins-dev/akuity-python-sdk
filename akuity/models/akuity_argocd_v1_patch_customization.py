from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_cluster_selector import AkuityArgocdV1ClusterSelector, AkuityArgocdV1ClusterSelectorDict


class AkuityArgocdV1PatchCustomization(SdkBaseModel):
    cluster_selector: Optional[AkuityArgocdV1ClusterSelector] = Field(default=UNSET, alias="clusterSelector")
    description: Optional[str] = UNSET
    patch: Optional[dict[str, Any]] = UNSET


class AkuityArgocdV1PatchCustomizationDict(TypedDict):
    cluster_selector: NotRequired[AkuityArgocdV1ClusterSelectorDict]
    description: NotRequired[str]
    patch: NotRequired[dict[str, Any]]
