from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GoogleRpcStatus(SdkBaseModel):
    code: Optional[int] = UNSET
    """gRPC status code (google.rpc.Code)"""

    details: Optional[list[dict[str, Any]]] = UNSET
    message: Optional[str] = UNSET


class GoogleRpcStatusDict(TypedDict):
    code: NotRequired[int]
    details: NotRequired[list[dict[str, Any]]]
    message: NotRequired[str]
