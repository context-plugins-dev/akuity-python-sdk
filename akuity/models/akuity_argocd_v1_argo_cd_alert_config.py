from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ArgoCdAlertConfig(SdkBaseModel):
    message: Optional[str] = UNSET
    url: Optional[str] = UNSET


class AkuityArgocdV1ArgoCdAlertConfigDict(TypedDict):
    message: NotRequired[str]
    url: NotRequired[str]
