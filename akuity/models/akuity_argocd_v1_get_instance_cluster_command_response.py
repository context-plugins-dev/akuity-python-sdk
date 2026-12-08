from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1GetInstanceClusterCommandResponse(SdkBaseModel):
    command: Optional[str] = UNSET
    variables: Optional[dict[str, str]] = UNSET


class AkuityArgocdV1GetInstanceClusterCommandResponseDict(TypedDict):
    command: NotRequired[str]
    variables: NotRequired[dict[str, str]]
