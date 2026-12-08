from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1AppSyncOptions(SdkBaseModel):
    auto_heal: Optional[bool] = Field(default=UNSET, alias="autoHeal")
    auto_sync: Optional[bool] = Field(default=UNSET, alias="autoSync")
    prune_resources: Optional[bool] = Field(default=UNSET, alias="pruneResources")
    sync_options_list: Optional[list[str]] = Field(default=UNSET, alias="syncOptionsList")


class AkuityArgocdV1AppSyncOptionsDict(TypedDict):
    auto_heal: NotRequired[bool]
    auto_sync: NotRequired[bool]
    prune_resources: NotRequired[bool]
    sync_options_list: NotRequired[list[str]]
