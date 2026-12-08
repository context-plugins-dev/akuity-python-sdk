from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_types_k8_sv1_group_version_kind import (
    AkuityTypesK8SV1GroupVersionKind,
    AkuityTypesK8SV1GroupVersionKindDict,
)
from .enums.akuity_types_k8_sv1_deprecated_info_severity import AkuityTypesK8SV1DeprecatedInfoSeverityOrStr


class AkuityTypesK8SV1DeprecatedInfo(SdkBaseModel):
    cluster_id: Optional[str] = Field(default=UNSET, alias="clusterId")
    deprecated: Optional[bool] = UNSET
    deprecated_in: Optional[str] = Field(default=UNSET, alias="deprecatedIn")
    group_version_kind: Optional[AkuityTypesK8SV1GroupVersionKind] = Field(default=UNSET, alias="groupVersionKind")
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    kubernetes_version: Optional[str] = Field(default=UNSET, alias="kubernetesVersion")
    message: Optional[str] = UNSET
    migrate_to: Optional[AkuityTypesK8SV1GroupVersionKind] = Field(default=UNSET, alias="migrateTo")
    resource_count: Optional[int] = Field(default=UNSET, alias="resourceCount")
    severity: Optional[AkuityTypesK8SV1DeprecatedInfoSeverityOrStr] = UNSET
    unavailable_in: Optional[str] = Field(default=UNSET, alias="unavailableIn")


class AkuityTypesK8SV1DeprecatedInfoDict(TypedDict):
    cluster_id: NotRequired[str]
    deprecated: NotRequired[bool]
    deprecated_in: NotRequired[str]
    group_version_kind: NotRequired[AkuityTypesK8SV1GroupVersionKindDict]
    instance_id: NotRequired[str]
    kubernetes_version: NotRequired[str]
    message: NotRequired[str]
    migrate_to: NotRequired[AkuityTypesK8SV1GroupVersionKindDict]
    resource_count: NotRequired[int]
    severity: NotRequired[AkuityTypesK8SV1DeprecatedInfoSeverityOrStr]
    unavailable_in: NotRequired[str]
