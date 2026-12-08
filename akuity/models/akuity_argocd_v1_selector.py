from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.akuity_argocd_v1_selector_operator import AkuityArgocdV1SelectorOperatorOrStr


class AkuityArgocdV1Selector(SdkBaseModel):
    key: Optional[str] = UNSET
    selector_operator: Optional[AkuityArgocdV1SelectorOperatorOrStr] = Field(default=UNSET, alias="selectorOperator")
    values: Optional[list[str]] = UNSET


class AkuityArgocdV1SelectorDict(TypedDict):
    key: NotRequired[str]
    selector_operator: NotRequired[AkuityArgocdV1SelectorOperatorOrStr]
    values: NotRequired[list[str]]
