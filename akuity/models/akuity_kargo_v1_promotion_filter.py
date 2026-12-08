from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityKargoV1PromotionFilter(SdkBaseModel):
    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    initiated_by: Optional[list[str]] = Field(default=UNSET, alias="initiatedBy")
    instance_id: Optional[list[str]] = Field(default=UNSET, alias="instanceId")
    instance_names: Optional[list[str]] = Field(default=UNSET, alias="instanceNames")
    projects: Optional[list[str]] = UNSET
    promotion_name: Optional[list[str]] = Field(default=UNSET, alias="promotionName")
    stage_name: Optional[list[str]] = Field(default=UNSET, alias="stageName")
    start_time: Optional[str] = Field(default=UNSET, alias="startTime")


class AkuityKargoV1PromotionFilterDict(TypedDict):
    end_time: NotRequired[str]
    initiated_by: NotRequired[list[str]]
    instance_id: NotRequired[list[str]]
    instance_names: NotRequired[list[str]]
    projects: NotRequired[list[str]]
    promotion_name: NotRequired[list[str]]
    stage_name: NotRequired[list[str]]
    start_time: NotRequired[str]
