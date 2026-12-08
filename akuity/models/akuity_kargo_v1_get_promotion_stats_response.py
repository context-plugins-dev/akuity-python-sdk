from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_promotion_stat import AkuityKargoV1PromotionStat, AkuityKargoV1PromotionStatDict


class AkuityKargoV1GetPromotionStatsResponse(SdkBaseModel):
    promotion_stats: Optional[list[AkuityKargoV1PromotionStat]] = Field(default=UNSET, alias="promotionStats")


class AkuityKargoV1GetPromotionStatsResponseDict(TypedDict):
    promotion_stats: NotRequired[list[AkuityKargoV1PromotionStatDict]]
