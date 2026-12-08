from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1KustomizeImage(SdkBaseModel):
    digest: Optional[str] = UNSET
    name: Optional[str] = UNSET
    new_name: Optional[str] = Field(default=UNSET, alias="newName")
    new_tag: Optional[str] = Field(default=UNSET, alias="newTag")
    tag_suffix: Optional[str] = Field(default=UNSET, alias="tagSuffix")


class AkuityArgocdV1KustomizeImageDict(TypedDict):
    digest: NotRequired[str]
    name: NotRequired[str]
    new_name: NotRequired[str]
    new_tag: NotRequired[str]
    tag_suffix: NotRequired[str]
