from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ArgoCdResourceSettings(SdkBaseModel):
    compare_options: Optional[str] = Field(default=UNSET, alias="compareOptions")
    exclusions: Optional[str] = UNSET
    inclusions: Optional[str] = UNSET


class AkuityArgocdV1ArgoCdResourceSettingsDict(TypedDict):
    compare_options: NotRequired[str]
    exclusions: NotRequired[str]
    inclusions: NotRequired[str]
