from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_promotion_event_details import (
    AkuityKargoV1PromotionEventDetails,
    AkuityKargoV1PromotionEventDetailsDict,
)


class AkuityKargoV1PromotionEvent(SdkBaseModel):
    details: Optional[AkuityKargoV1PromotionEventDetails] = UNSET
    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    id: Optional[str] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    promotion_name: Optional[str] = Field(default=UNSET, alias="promotionName")
    result_message: Optional[str] = Field(default=UNSET, alias="resultMessage")
    result_phase: Optional[str] = Field(default=UNSET, alias="resultPhase")
    start_time: Optional[str] = Field(default=UNSET, alias="startTime")


class AkuityKargoV1PromotionEventDict(TypedDict):
    details: NotRequired[AkuityKargoV1PromotionEventDetailsDict]
    end_time: NotRequired[str]
    id: NotRequired[str]
    instance_id: NotRequired[str]
    promotion_name: NotRequired[str]
    result_message: NotRequired[str]
    result_phase: NotRequired[str]
    start_time: NotRequired[str]
