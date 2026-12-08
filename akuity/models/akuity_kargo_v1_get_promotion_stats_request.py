from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_promotion_filter import AkuityKargoV1PromotionFilter, AkuityKargoV1PromotionFilterDict
from .enums.akuity_kargo_v1_promotion_group_field import AkuityKargoV1PromotionGroupFieldOrStr
from .enums.akuity_types_misc_v1_group_by_interval import AkuityTypesMiscV1GroupByIntervalOrStr


class AkuityKargoV1GetPromotionStatsRequest(SdkBaseModel):
    filter: Optional[AkuityKargoV1PromotionFilter] = UNSET
    group_by_field: Optional[AkuityKargoV1PromotionGroupFieldOrStr] = Field(default=UNSET, alias="groupByField")
    interval: Optional[AkuityTypesMiscV1GroupByIntervalOrStr] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityKargoV1GetPromotionStatsRequestDict(TypedDict):
    filter: NotRequired[AkuityKargoV1PromotionFilterDict]
    group_by_field: NotRequired[AkuityKargoV1PromotionGroupFieldOrStr]
    interval: NotRequired[AkuityTypesMiscV1GroupByIntervalOrStr]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
