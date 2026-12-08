from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_promotion_event import AkuityKargoV1PromotionEvent, AkuityKargoV1PromotionEventDict


class AkuityKargoV1GetPromotionEventsResponse(SdkBaseModel):
    count: Optional[str] = UNSET
    field_result: Optional[list[str]] = Field(default=UNSET, alias="fieldResult")
    promotion_events: Optional[list[AkuityKargoV1PromotionEvent]] = Field(default=UNSET, alias="promotionEvents")


class AkuityKargoV1GetPromotionEventsResponseDict(TypedDict):
    count: NotRequired[str]
    field_result: NotRequired[list[str]]
    promotion_events: NotRequired[list[AkuityKargoV1PromotionEventDict]]
