from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ArgoCdWebTerminalConfig(SdkBaseModel):
    enabled: Optional[bool] = UNSET
    shells: Optional[str] = UNSET


class AkuityArgocdV1ArgoCdWebTerminalConfigDict(TypedDict):
    enabled: NotRequired[bool]
    shells: NotRequired[str]
