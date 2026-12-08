from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityKargoV1OperationInitiator(SdkBaseModel):
    automated: Optional[bool] = UNSET
    username: Optional[str] = UNSET


class AkuityKargoV1OperationInitiatorDict(TypedDict):
    automated: NotRequired[bool]
    username: NotRequired[str]
