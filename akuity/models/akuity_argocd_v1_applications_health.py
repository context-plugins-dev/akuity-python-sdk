from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ApplicationsHealth(SdkBaseModel):
    degraded_count: Optional[int] = Field(default=UNSET, alias="degradedCount")
    healthy_count: Optional[int] = Field(default=UNSET, alias="healthyCount")
    missing_count: Optional[int] = Field(default=UNSET, alias="missingCount")
    progressing_count: Optional[int] = Field(default=UNSET, alias="progressingCount")
    suspended_count: Optional[int] = Field(default=UNSET, alias="suspendedCount")
    unknown_count: Optional[int] = Field(default=UNSET, alias="unknownCount")


class AkuityArgocdV1ApplicationsHealthDict(TypedDict):
    degraded_count: NotRequired[int]
    healthy_count: NotRequired[int]
    missing_count: NotRequired[int]
    progressing_count: NotRequired[int]
    suspended_count: NotRequired[int]
    unknown_count: NotRequired[int]
