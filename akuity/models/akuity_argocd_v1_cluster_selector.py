from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_selector import AkuityArgocdV1Selector, AkuityArgocdV1SelectorDict


class AkuityArgocdV1ClusterSelector(SdkBaseModel):
    label_filters: Optional[list[AkuityArgocdV1Selector]] = Field(default=UNSET, alias="labelFilters")
    name_filters: Optional[list[AkuityArgocdV1Selector]] = Field(default=UNSET, alias="nameFilters")


class AkuityArgocdV1ClusterSelectorDict(TypedDict):
    label_filters: NotRequired[list[AkuityArgocdV1SelectorDict]]
    name_filters: NotRequired[list[AkuityArgocdV1SelectorDict]]
