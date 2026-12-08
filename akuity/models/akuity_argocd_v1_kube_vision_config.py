from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_additional_attribute_rule import (
    AkuityArgocdV1AdditionalAttributeRule,
    AkuityArgocdV1AdditionalAttributeRuleDict,
)
from .akuity_argocd_v1_ai_config import AkuityArgocdV1AiConfig, AkuityArgocdV1AiConfigDict
from .akuity_argocd_v1_cve_scan_config import AkuityArgocdV1CveScanConfig, AkuityArgocdV1CveScanConfigDict


class AkuityArgocdV1KubeVisionConfig(SdkBaseModel):
    additional_attributes: Optional[list[AkuityArgocdV1AdditionalAttributeRule]] = Field(
        default=UNSET, alias="additionalAttributes"
    )
    ai_config: Optional[AkuityArgocdV1AiConfig] = Field(default=UNSET, alias="aiConfig")
    cve_scan_config: Optional[AkuityArgocdV1CveScanConfig] = Field(default=UNSET, alias="cveScanConfig")


class AkuityArgocdV1KubeVisionConfigDict(TypedDict):
    additional_attributes: NotRequired[list[AkuityArgocdV1AdditionalAttributeRuleDict]]
    ai_config: NotRequired[AkuityArgocdV1AiConfigDict]
    cve_scan_config: NotRequired[AkuityArgocdV1CveScanConfigDict]
