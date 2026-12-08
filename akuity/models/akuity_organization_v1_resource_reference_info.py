from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_types_k8_sv1_group_version_kind import (
    AkuityTypesK8SV1GroupVersionKind,
    AkuityTypesK8SV1GroupVersionKindDict,
)


class AkuityOrganizationV1ResourceReferenceInfo(SdkBaseModel):
    group_version_kind: Optional[AkuityTypesK8SV1GroupVersionKind] = Field(default=UNSET, alias="groupVersionKind")
    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    namespace: Optional[str] = UNSET


class AkuityOrganizationV1ResourceReferenceInfoDict(TypedDict):
    group_version_kind: NotRequired[AkuityTypesK8SV1GroupVersionKindDict]
    id: NotRequired[str]
    name: NotRequired[str]
    namespace: NotRequired[str]
