from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1SyncOperationStat(SdkBaseModel):
    average_map: Optional[dict[str, float]] = Field(default=UNSET, alias="averageMap")
    count_map: Optional[dict[str, int]] = Field(default=UNSET, alias="countMap")
    interval_start: Optional[str] = Field(default=UNSET, alias="intervalStart")


class AkuityArgocdV1SyncOperationStatDict(TypedDict):
    average_map: NotRequired[dict[str, float]]
    count_map: NotRequired[dict[str, int]]
    interval_start: NotRequired[str]
