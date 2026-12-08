from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1AppsetPlugins(SdkBaseModel):
    base_url: Optional[str] = Field(default=UNSET, alias="baseUrl")
    name: Optional[str] = UNSET
    request_timeout: Optional[int] = Field(default=UNSET, alias="requestTimeout")
    token: Optional[str] = UNSET


class AkuityArgocdV1AppsetPluginsDict(TypedDict):
    base_url: NotRequired[str]
    name: NotRequired[str]
    request_timeout: NotRequired[int]
    token: NotRequired[str]
