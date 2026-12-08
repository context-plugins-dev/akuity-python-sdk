from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .akuity_argocd_v1_source_info import AkuityArgocdV1SourceInfo, AkuityArgocdV1SourceInfoDict


class AkuityArgocdV1StatusSourceUpdate(SdkBaseModel):
    cancelled: Optional[bool] = UNSET
    initiator: Optional[str] = UNSET
    sources: Optional[AkuityArgocdV1SourceInfo] = UNSET
    start_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTimestamp")


class AkuityArgocdV1StatusSourceUpdateDict(TypedDict):
    cancelled: NotRequired[bool]
    initiator: NotRequired[str]
    sources: NotRequired[AkuityArgocdV1SourceInfoDict]
    start_timestamp: NotRequired[RFC3339DateTime]
