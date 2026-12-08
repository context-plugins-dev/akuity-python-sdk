from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_cluster_resource import (
    AkuityOrganizationV1ClusterResource,
    AkuityOrganizationV1ClusterResourceDict,
)
from .akuity_organization_v1_pod_info import AkuityOrganizationV1PodInfo, AkuityOrganizationV1PodInfoDict
from .akuity_organization_v1_resource_reference_info import (
    AkuityOrganizationV1ResourceReferenceInfo,
    AkuityOrganizationV1ResourceReferenceInfoDict,
)
from .akuity_types_k8_sv1_resource_type import AkuityTypesK8SV1ResourceType, AkuityTypesK8SV1ResourceTypeDict


class AkuityOrganizationV1GetKubernetesResourceDetailResponse(SdkBaseModel):
    child_types: Optional[list[AkuityTypesK8SV1ResourceType]] = Field(default=UNSET, alias="childTypes")
    owner_info: Optional[list[AkuityOrganizationV1ResourceReferenceInfo]] = Field(default=UNSET, alias="ownerInfo")
    pod_info: Optional[list[AkuityOrganizationV1PodInfo]] = Field(default=UNSET, alias="podInfo")
    resource: Optional[AkuityOrganizationV1ClusterResource] = UNSET


class AkuityOrganizationV1GetKubernetesResourceDetailResponseDict(TypedDict):
    child_types: NotRequired[list[AkuityTypesK8SV1ResourceTypeDict]]
    owner_info: NotRequired[list[AkuityOrganizationV1ResourceReferenceInfoDict]]
    pod_info: NotRequired[list[AkuityOrganizationV1PodInfoDict]]
    resource: NotRequired[AkuityOrganizationV1ClusterResourceDict]
