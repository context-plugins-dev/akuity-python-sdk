from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1InstanceAccountCapabilities(SdkBaseModel):
    api_key: Optional[bool] = Field(default=UNSET, alias="apiKey")
    login: Optional[bool] = UNSET


class AkuityArgocdV1InstanceAccountCapabilitiesDict(TypedDict):
    api_key: NotRequired[bool]
    login: NotRequired[bool]
