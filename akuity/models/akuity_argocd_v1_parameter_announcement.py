from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ParameterAnnouncement(SdkBaseModel):
    array: Optional[list[str]] = UNSET
    collection_type: Optional[str] = Field(default=UNSET, alias="collectionType")
    item_type: Optional[str] = Field(default=UNSET, alias="itemType")
    map: Optional[dict[str, str]] = UNSET
    name: Optional[str] = UNSET
    required: Optional[bool] = UNSET
    string: Optional[str] = UNSET
    title: Optional[str] = UNSET
    tooltip: Optional[str] = UNSET


class AkuityArgocdV1ParameterAnnouncementDict(TypedDict):
    array: NotRequired[list[str]]
    collection_type: NotRequired[str]
    item_type: NotRequired[str]
    map: NotRequired[dict[str, str]]
    name: NotRequired[str]
    required: NotRequired[bool]
    string: NotRequired[str]
    title: NotRequired[str]
    tooltip: NotRequired[str]
