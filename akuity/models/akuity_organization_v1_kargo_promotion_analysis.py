from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1KargoPromotionAnalysis(SdkBaseModel):
    freight: Optional[str] = UNSET
    project: Optional[str] = UNSET
    re_analyze: Optional[bool] = Field(default=UNSET, alias="reAnalyze")
    stage: Optional[str] = UNSET


class AkuityOrganizationV1KargoPromotionAnalysisDict(TypedDict):
    freight: NotRequired[str]
    project: NotRequired[str]
    re_analyze: NotRequired[bool]
    stage: NotRequired[str]
