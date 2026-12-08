from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_kubernetes_node import (
    AkuityOrganizationV1KubernetesNode,
    AkuityOrganizationV1KubernetesNodeDict,
)
from .enums.akuity_organization_v1_fill_value_unit import AkuityOrganizationV1FillValueUnitOrStr


class AkuityOrganizationV1ListKubernetesNodesResponse(SdkBaseModel):
    fill_value_unit: Optional[AkuityOrganizationV1FillValueUnitOrStr] = Field(default=UNSET, alias="fillValueUnit")
    max_fill_value: Optional[float] = Field(default=UNSET, alias="maxFillValue")
    min_fill_value: Optional[float] = Field(default=UNSET, alias="minFillValue")
    nodes: Optional[list[AkuityOrganizationV1KubernetesNode]] = UNSET


class AkuityOrganizationV1ListKubernetesNodesResponseDict(TypedDict):
    fill_value_unit: NotRequired[AkuityOrganizationV1FillValueUnitOrStr]
    max_fill_value: NotRequired[float]
    min_fill_value: NotRequired[float]
    nodes: NotRequired[list[AkuityOrganizationV1KubernetesNodeDict]]
