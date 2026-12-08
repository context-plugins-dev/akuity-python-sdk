from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_types_secrets_v1_label_selector_requirement import (
    AkuityTypesSecretsV1LabelSelectorRequirement,
    AkuityTypesSecretsV1LabelSelectorRequirementDict,
)


class AkuityTypesSecretsV1ObjectSelector(SdkBaseModel):
    match_expressions: Optional[list[AkuityTypesSecretsV1LabelSelectorRequirement]] = Field(
        default=UNSET, alias="matchExpressions"
    )
    match_labels: Optional[dict[str, str]] = Field(default=UNSET, alias="matchLabels")


class AkuityTypesSecretsV1ObjectSelectorDict(TypedDict):
    match_expressions: NotRequired[list[AkuityTypesSecretsV1LabelSelectorRequirementDict]]
    match_labels: NotRequired[dict[str, str]]
