from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityKargoV1RecoveryTimeData(SdkBaseModel):
    phase: Optional[str] = UNSET
    phase_change_time: Optional[str] = Field(default=UNSET, alias="phaseChangeTime")
    stage_name: Optional[str] = Field(default=UNSET, alias="stageName")


class AkuityKargoV1RecoveryTimeDataDict(TypedDict):
    phase: NotRequired[str]
    phase_change_time: NotRequired[str]
    stage_name: NotRequired[str]
