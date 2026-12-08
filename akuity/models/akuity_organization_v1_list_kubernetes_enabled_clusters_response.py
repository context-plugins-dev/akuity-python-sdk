from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_enabled_cluster import (
    AkuityOrganizationV1EnabledCluster,
    AkuityOrganizationV1EnabledClusterDict,
)


class AkuityOrganizationV1ListKubernetesEnabledClustersResponse(SdkBaseModel):
    clusters: Optional[list[AkuityOrganizationV1EnabledCluster]] = UNSET


class AkuityOrganizationV1ListKubernetesEnabledClustersResponseDict(TypedDict):
    clusters: NotRequired[list[AkuityOrganizationV1EnabledClusterDict]]
