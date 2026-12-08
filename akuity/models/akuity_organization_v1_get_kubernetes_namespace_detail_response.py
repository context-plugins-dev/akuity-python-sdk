from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_namespace_detail import (
    AkuityOrganizationV1NamespaceDetail,
    AkuityOrganizationV1NamespaceDetailDict,
)


class AkuityOrganizationV1GetKubernetesNamespaceDetailResponse(SdkBaseModel):
    namespace_detail: Optional[AkuityOrganizationV1NamespaceDetail] = Field(default=UNSET, alias="namespaceDetail")


class AkuityOrganizationV1GetKubernetesNamespaceDetailResponseDict(TypedDict):
    namespace_detail: NotRequired[AkuityOrganizationV1NamespaceDetailDict]
