from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_argo_cd_application_info import (
    AkuityOrganizationV1ArgoCdApplicationInfo,
    AkuityOrganizationV1ArgoCdApplicationInfoDict,
)
from .akuity_types_k8_sv1_deprecated_info import AkuityTypesK8SV1DeprecatedInfo, AkuityTypesK8SV1DeprecatedInfoDict
from .enums.akuity_types_k8_sv1_resource_category import AkuityTypesK8SV1ResourceCategoryOrStr


class AkuityOrganizationV1ClusterResource(SdkBaseModel):
    annotations: Optional[dict[str, str]] = UNSET
    argocd_application_info: Optional[AkuityOrganizationV1ArgoCdApplicationInfo] = Field(
        default=UNSET, alias="argocdApplicationInfo"
    )
    category: Optional[AkuityTypesK8SV1ResourceCategoryOrStr] = UNSET
    cluster_id: Optional[str] = Field(default=UNSET, alias="clusterId")
    columns: Optional[dict[str, str]] = UNSET
    create_time: Optional[str] = Field(default=UNSET, alias="createTime")
    delete_time: Optional[str] = Field(default=UNSET, alias="deleteTime")
    deprecated_info: Optional[AkuityTypesK8SV1DeprecatedInfo] = Field(default=UNSET, alias="deprecatedInfo")
    group: Optional[str] = UNSET
    has_child_objects: Optional[bool] = Field(default=UNSET, alias="hasChildObjects")
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    kind: Optional[str] = UNSET
    labels: Optional[dict[str, str]] = UNSET
    name: Optional[str] = UNSET
    namespace: Optional[str] = UNSET
    owner_id: Optional[str] = Field(default=UNSET, alias="ownerId")
    reference_resources: Optional[list[str]] = Field(default=UNSET, alias="referenceResources")
    uid: Optional[str] = UNSET
    version: Optional[str] = UNSET


class AkuityOrganizationV1ClusterResourceDict(TypedDict):
    annotations: NotRequired[dict[str, str]]
    argocd_application_info: NotRequired[AkuityOrganizationV1ArgoCdApplicationInfoDict]
    category: NotRequired[AkuityTypesK8SV1ResourceCategoryOrStr]
    cluster_id: NotRequired[str]
    columns: NotRequired[dict[str, str]]
    create_time: NotRequired[str]
    delete_time: NotRequired[str]
    deprecated_info: NotRequired[AkuityTypesK8SV1DeprecatedInfoDict]
    group: NotRequired[str]
    has_child_objects: NotRequired[bool]
    instance_id: NotRequired[str]
    kind: NotRequired[str]
    labels: NotRequired[dict[str, str]]
    name: NotRequired[str]
    namespace: NotRequired[str]
    owner_id: NotRequired[str]
    reference_resources: NotRequired[list[str]]
    uid: NotRequired[str]
    version: NotRequired[str]
