from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_namespace_detail import (
    AkuityOrganizationV1NamespaceDetail,
    AkuityOrganizationV1NamespaceDetailDict,
)
from .enums.akuity_organization_v1_fill_value_unit import AkuityOrganizationV1FillValueUnitOrStr


class AkuityOrganizationV1ListKubernetesNamespacesDetailsResponse(SdkBaseModel):
    fill_value_unit: Optional[AkuityOrganizationV1FillValueUnitOrStr] = Field(default=UNSET, alias="fillValueUnit")
    max_fill_value: Optional[float] = Field(default=UNSET, alias="maxFillValue")
    min_fill_value: Optional[float] = Field(default=UNSET, alias="minFillValue")
    namespaces_details: Optional[list[AkuityOrganizationV1NamespaceDetail]] = Field(
        default=UNSET, alias="namespacesDetails"
    )


class AkuityOrganizationV1ListKubernetesNamespacesDetailsResponseDict(TypedDict):
    fill_value_unit: NotRequired[AkuityOrganizationV1FillValueUnitOrStr]
    max_fill_value: NotRequired[float]
    min_fill_value: NotRequired[float]
    namespaces_details: NotRequired[list[AkuityOrganizationV1NamespaceDetailDict]]
