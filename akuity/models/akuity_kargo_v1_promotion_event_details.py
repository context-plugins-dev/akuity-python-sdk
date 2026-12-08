from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_operation_initiator import AkuityKargoV1OperationInitiator, AkuityKargoV1OperationInitiatorDict


class AkuityKargoV1PromotionEventDetails(SdkBaseModel):
    freight_alias: Optional[str] = Field(default=UNSET, alias="freightAlias")
    freight_creation_time: Optional[str] = Field(default=UNSET, alias="freightCreationTime")
    freight_name: Optional[str] = Field(default=UNSET, alias="freightName")
    initiated_by: Optional[AkuityKargoV1OperationInitiator] = Field(default=UNSET, alias="initiatedBy")
    miscellaneous: Optional[dict[str, Any]] = UNSET
    project: Optional[str] = UNSET
    promotion_status: Optional[str] = Field(default=UNSET, alias="promotionStatus")
    stage: Optional[str] = UNSET
    verification_end_time: Optional[str] = Field(default=UNSET, alias="verificationEndTime")
    verification_start_time: Optional[str] = Field(default=UNSET, alias="verificationStartTime")
    verification_status: Optional[str] = Field(default=UNSET, alias="verificationStatus")


class AkuityKargoV1PromotionEventDetailsDict(TypedDict):
    freight_alias: NotRequired[str]
    freight_creation_time: NotRequired[str]
    freight_name: NotRequired[str]
    initiated_by: NotRequired[AkuityKargoV1OperationInitiatorDict]
    miscellaneous: NotRequired[dict[str, Any]]
    project: NotRequired[str]
    promotion_status: NotRequired[str]
    stage: NotRequired[str]
    verification_end_time: NotRequired[str]
    verification_start_time: NotRequired[str]
    verification_status: NotRequired[str]
