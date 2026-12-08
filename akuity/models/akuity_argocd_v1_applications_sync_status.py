from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ApplicationsSyncStatus(SdkBaseModel):
    out_of_sync_count: Optional[int] = Field(default=UNSET, alias="outOfSyncCount")
    synced_count: Optional[int] = Field(default=UNSET, alias="syncedCount")
    unknown_count: Optional[int] = Field(default=UNSET, alias="unknownCount")


class AkuityArgocdV1ApplicationsSyncStatusDict(TypedDict):
    out_of_sync_count: NotRequired[int]
    synced_count: NotRequired[int]
    unknown_count: NotRequired[int]
