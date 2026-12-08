from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_promotion_filter import AkuityKargoV1PromotionFilter, AkuityKargoV1PromotionFilterDict
from .enums.akuity_kargo_v1_promotion_field import AkuityKargoV1PromotionFieldOrStr


class AkuityKargoV1GetPromotionEventsRequest(SdkBaseModel):
    field: Optional[AkuityKargoV1PromotionFieldOrStr] = UNSET
    field_like: Optional[str] = Field(default=UNSET, alias="fieldLike")
    filter: Optional[AkuityKargoV1PromotionFilter] = UNSET
    limit: Optional[str] = UNSET
    offset: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityKargoV1GetPromotionEventsRequestDict(TypedDict):
    field: NotRequired[AkuityKargoV1PromotionFieldOrStr]
    field_like: NotRequired[str]
    filter: NotRequired[AkuityKargoV1PromotionFilterDict]
    limit: NotRequired[str]
    offset: NotRequired[str]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
