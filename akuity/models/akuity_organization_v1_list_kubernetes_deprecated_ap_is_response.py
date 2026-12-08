from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_types_k8_sv1_deprecated_info import AkuityTypesK8SV1DeprecatedInfo, AkuityTypesK8SV1DeprecatedInfoDict


class AkuityOrganizationV1ListKubernetesDeprecatedApIsResponse(SdkBaseModel):
    apis: Optional[list[AkuityTypesK8SV1DeprecatedInfo]] = UNSET
    total_count: Optional[int] = Field(default=UNSET, alias="totalCount")


class AkuityOrganizationV1ListKubernetesDeprecatedApIsResponseDict(TypedDict):
    apis: NotRequired[list[AkuityTypesK8SV1DeprecatedInfoDict]]
    total_count: NotRequired[int]
