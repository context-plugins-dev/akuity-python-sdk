from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1LabelSelectorRequirement(SdkBaseModel):
    key: Optional[str] = UNSET
    operator: Optional[str] = UNSET
    values: Optional[list[str]] = UNSET


class AkuityArgocdV1LabelSelectorRequirementDict(TypedDict):
    key: NotRequired[str]
    operator: NotRequired[str]
    values: NotRequired[list[str]]
