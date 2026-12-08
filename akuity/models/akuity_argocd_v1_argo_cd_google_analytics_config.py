from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ArgoCdGoogleAnalyticsConfig(SdkBaseModel):
    anonymize_users: Optional[bool] = Field(default=UNSET, alias="anonymizeUsers")
    tracking_id: Optional[str] = Field(default=UNSET, alias="trackingId")


class AkuityArgocdV1ArgoCdGoogleAnalyticsConfigDict(TypedDict):
    anonymize_users: NotRequired[bool]
    tracking_id: NotRequired[str]
