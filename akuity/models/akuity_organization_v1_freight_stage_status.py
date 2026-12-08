from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1FreightStageStatus(SdkBaseModel):
    exists: Optional[bool] = UNSET
    rolled_back: Optional[bool] = Field(default=UNSET, alias="rolledBack")
    stage: Optional[str] = UNSET
    verified: Optional[bool] = UNSET


class AkuityOrganizationV1FreightStageStatusDict(TypedDict):
    exists: NotRequired[bool]
    rolled_back: NotRequired[bool]
    stage: NotRequired[str]
    verified: NotRequired[bool]
