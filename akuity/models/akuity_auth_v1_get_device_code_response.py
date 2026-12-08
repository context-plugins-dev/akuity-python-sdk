from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityAuthV1GetDeviceCodeResponse(SdkBaseModel):
    device_code: Optional[str] = Field(default=UNSET, alias="deviceCode")
    expires_in_seconds: Optional[int] = Field(default=UNSET, alias="expiresInSeconds")
    interval_seconds: Optional[int] = Field(default=UNSET, alias="intervalSeconds")
    user_code: Optional[str] = Field(default=UNSET, alias="userCode")
    verification_uri: Optional[str] = Field(default=UNSET, alias="verificationUri")
    verification_uri_complete: Optional[str] = Field(default=UNSET, alias="verificationUriComplete")


class AkuityAuthV1GetDeviceCodeResponseDict(TypedDict):
    device_code: NotRequired[str]
    expires_in_seconds: NotRequired[int]
    interval_seconds: NotRequired[int]
    user_code: NotRequired[str]
    verification_uri: NotRequired[str]
    verification_uri_complete: NotRequired[str]
