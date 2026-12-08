from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1DeepLink(SdkBaseModel):
    description: Optional[str] = UNSET
    icon_class: Optional[str] = Field(default=UNSET, alias="iconClass")
    if_: Optional[str] = Field(default=UNSET, alias="if")
    title: Optional[str] = UNSET
    url: Optional[str] = UNSET


class AkuityArgocdV1DeepLinkDict(TypedDict):
    description: NotRequired[str]
    icon_class: NotRequired[str]
    if_: NotRequired[str]
    title: NotRequired[str]
    url: NotRequired[str]
