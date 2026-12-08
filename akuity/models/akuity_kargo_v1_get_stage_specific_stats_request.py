from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_promotion_filter import AkuityKargoV1PromotionFilter, AkuityKargoV1PromotionFilterDict


class AkuityKargoV1GetStageSpecificStatsRequest(SdkBaseModel):
    filter: Optional[AkuityKargoV1PromotionFilter] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityKargoV1GetStageSpecificStatsRequestDict(TypedDict):
    filter: NotRequired[AkuityKargoV1PromotionFilterDict]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
