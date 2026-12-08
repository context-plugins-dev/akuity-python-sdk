from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_types_k8_sv1_column_info import AkuityTypesK8SV1ColumnInfo, AkuityTypesK8SV1ColumnInfoDict
from .akuity_types_k8_sv1_deprecated_info import AkuityTypesK8SV1DeprecatedInfo, AkuityTypesK8SV1DeprecatedInfoDict
from .akuity_types_k8_sv1_group_version_kind import (
    AkuityTypesK8SV1GroupVersionKind,
    AkuityTypesK8SV1GroupVersionKindDict,
)
from .enums.akuity_types_k8_sv1_resource_category import AkuityTypesK8SV1ResourceCategoryOrStr


class AkuityTypesK8SV1ResourceType(SdkBaseModel):
    category: Optional[AkuityTypesK8SV1ResourceCategoryOrStr] = UNSET
    cluster_scoped: Optional[bool] = Field(default=UNSET, alias="clusterScoped")
    columns: Optional[list[AkuityTypesK8SV1ColumnInfo]] = UNSET
    deprecated_info: Optional[AkuityTypesK8SV1DeprecatedInfo] = Field(default=UNSET, alias="deprecatedInfo")
    group_version_kind: Optional[AkuityTypesK8SV1GroupVersionKind] = Field(default=UNSET, alias="groupVersionKind")


class AkuityTypesK8SV1ResourceTypeDict(TypedDict):
    category: NotRequired[AkuityTypesK8SV1ResourceCategoryOrStr]
    cluster_scoped: NotRequired[bool]
    columns: NotRequired[list[AkuityTypesK8SV1ColumnInfoDict]]
    deprecated_info: NotRequired[AkuityTypesK8SV1DeprecatedInfoDict]
    group_version_kind: NotRequired[AkuityTypesK8SV1GroupVersionKindDict]
