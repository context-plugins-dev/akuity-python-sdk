from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_cluster_resource import (
    AkuityOrganizationV1ClusterResource,
    AkuityOrganizationV1ClusterResourceDict,
)


class AkuityOrganizationV1SpotlightSearchKubernetesResourcesResponse(SdkBaseModel):
    count: Optional[int] = UNSET
    resources: Optional[list[AkuityOrganizationV1ClusterResource]] = UNSET


class AkuityOrganizationV1SpotlightSearchKubernetesResourcesResponseDict(TypedDict):
    count: NotRequired[int]
    resources: NotRequired[list[AkuityOrganizationV1ClusterResourceDict]]
