from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityKargoV1LeadTimeData(SdkBaseModel):
    freight_creation_time: Optional[str] = Field(default=UNSET, alias="freightCreationTime")
    lead_time: Optional[float] = Field(default=UNSET, alias="leadTime")
    promotion_end_time: Optional[str] = Field(default=UNSET, alias="promotionEndTime")
    stage_name: Optional[str] = Field(default=UNSET, alias="stageName")


class AkuityKargoV1LeadTimeDataDict(TypedDict):
    freight_creation_time: NotRequired[str]
    lead_time: NotRequired[float]
    promotion_end_time: NotRequired[str]
    stage_name: NotRequired[str]
