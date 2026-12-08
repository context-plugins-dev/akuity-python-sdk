from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityKargoV1GarbageCollectorConfig(SdkBaseModel):
    max_retained_freight: Optional[int] = Field(default=UNSET, alias="maxRetainedFreight")
    max_retained_promotions: Optional[int] = Field(default=UNSET, alias="maxRetainedPromotions")
    min_freight_deletion_age: Optional[int] = Field(default=UNSET, alias="minFreightDeletionAge")
    min_promotion_deletion_age: Optional[int] = Field(default=UNSET, alias="minPromotionDeletionAge")


class AkuityKargoV1GarbageCollectorConfigDict(TypedDict):
    max_retained_freight: NotRequired[int]
    max_retained_promotions: NotRequired[int]
    min_freight_deletion_age: NotRequired[int]
    min_promotion_deletion_age: NotRequired[int]
