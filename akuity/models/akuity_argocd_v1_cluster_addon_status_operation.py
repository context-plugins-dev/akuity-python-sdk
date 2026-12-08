from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ClusterAddonStatusOperation(SdkBaseModel):
    initiator: Optional[str] = UNSET
    prune: Optional[bool] = UNSET
    revision: Optional[str] = UNSET
    sync_options: Optional[list[str]] = Field(default=UNSET, alias="syncOptions")


class AkuityArgocdV1ClusterAddonStatusOperationDict(TypedDict):
    initiator: NotRequired[str]
    prune: NotRequired[bool]
    revision: NotRequired[str]
    sync_options: NotRequired[list[str]]
