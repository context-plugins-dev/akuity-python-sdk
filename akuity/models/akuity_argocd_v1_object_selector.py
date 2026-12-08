from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_label_selector_requirement import (
    AkuityArgocdV1LabelSelectorRequirement,
    AkuityArgocdV1LabelSelectorRequirementDict,
)


class AkuityArgocdV1ObjectSelector(SdkBaseModel):
    match_expressions: Optional[list[AkuityArgocdV1LabelSelectorRequirement]] = Field(
        default=UNSET, alias="matchExpressions"
    )
    match_labels: Optional[dict[str, str]] = Field(default=UNSET, alias="matchLabels")


class AkuityArgocdV1ObjectSelectorDict(TypedDict):
    match_expressions: NotRequired[list[AkuityArgocdV1LabelSelectorRequirementDict]]
    match_labels: NotRequired[dict[str, str]]
