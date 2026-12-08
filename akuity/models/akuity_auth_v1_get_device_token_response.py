from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityAuthV1GetDeviceTokenResponse(SdkBaseModel):
    access_token: Optional[str] = Field(default=UNSET, alias="accessToken")


class AkuityAuthV1GetDeviceTokenResponseDict(TypedDict):
    access_token: NotRequired[str]
