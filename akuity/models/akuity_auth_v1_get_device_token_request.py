from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityAuthV1GetDeviceTokenRequest(SdkBaseModel):
    device_code: Optional[str] = Field(default=UNSET, alias="deviceCode")


class AkuityAuthV1GetDeviceTokenRequestDict(TypedDict):
    device_code: NotRequired[str]
