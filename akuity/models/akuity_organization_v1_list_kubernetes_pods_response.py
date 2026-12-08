from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_kubernetes_pod import (
    AkuityOrganizationV1KubernetesPod,
    AkuityOrganizationV1KubernetesPodDict,
)
from .enums.akuity_organization_v1_fill_value_unit import AkuityOrganizationV1FillValueUnitOrStr


class AkuityOrganizationV1ListKubernetesPodsResponse(SdkBaseModel):
    fill_value_unit: Optional[AkuityOrganizationV1FillValueUnitOrStr] = Field(default=UNSET, alias="fillValueUnit")
    max_fill_value: Optional[float] = Field(default=UNSET, alias="maxFillValue")
    min_fill_value: Optional[float] = Field(default=UNSET, alias="minFillValue")
    pods: Optional[list[AkuityOrganizationV1KubernetesPod]] = UNSET


class AkuityOrganizationV1ListKubernetesPodsResponseDict(TypedDict):
    fill_value_unit: NotRequired[AkuityOrganizationV1FillValueUnitOrStr]
    max_fill_value: NotRequired[float]
    min_fill_value: NotRequired[float]
    pods: NotRequired[list[AkuityOrganizationV1KubernetesPodDict]]
