from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ArgoCdKustomizeSettings(SdkBaseModel):
    build_options: Optional[str] = Field(default=UNSET, alias="buildOptions")
    enabled: Optional[bool] = UNSET


class AkuityArgocdV1ArgoCdKustomizeSettingsDict(TypedDict):
    build_options: NotRequired[str]
    enabled: NotRequired[bool]
