from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1OperationInitiator(SdkBaseModel):
    automated: Optional[bool] = UNSET
    username: Optional[str] = UNSET


class AkuityArgocdV1OperationInitiatorDict(TypedDict):
    automated: NotRequired[bool]
    username: NotRequired[str]
