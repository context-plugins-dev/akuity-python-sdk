from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_lead_time_data import AkuityKargoV1LeadTimeData, AkuityKargoV1LeadTimeDataDict
from .akuity_kargo_v1_recovery_time_data import AkuityKargoV1RecoveryTimeData, AkuityKargoV1RecoveryTimeDataDict


class AkuityKargoV1GetStageSpecificStatsResponse(SdkBaseModel):
    lead_time_data: Optional[list[AkuityKargoV1LeadTimeData]] = Field(default=UNSET, alias="leadTimeData")
    recovery_time_data: Optional[list[AkuityKargoV1RecoveryTimeData]] = Field(default=UNSET, alias="recoveryTimeData")


class AkuityKargoV1GetStageSpecificStatsResponseDict(TypedDict):
    lead_time_data: NotRequired[list[AkuityKargoV1LeadTimeDataDict]]
    recovery_time_data: NotRequired[list[AkuityKargoV1RecoveryTimeDataDict]]
