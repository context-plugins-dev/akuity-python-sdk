from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AkuityArgocdV1SourceUpdateResult(SdkBaseModel):
    attempts: Optional[int] = UNSET
    cancelled: Optional[bool] = UNSET
    changes: Optional[dict[str, Any]] = UNSET
    commit_sha: Optional[str] = Field(default=UNSET, alias="commitSha")
    completed_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="completedTimestamp")
    error: Optional[str] = UNSET
    initiator: Optional[str] = UNSET
    start_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTimestamp")


class AkuityArgocdV1SourceUpdateResultDict(TypedDict):
    attempts: NotRequired[int]
    cancelled: NotRequired[bool]
    changes: NotRequired[dict[str, Any]]
    commit_sha: NotRequired[str]
    completed_timestamp: NotRequired[RFC3339DateTime]
    error: NotRequired[str]
    initiator: NotRequired[str]
    start_timestamp: NotRequired[RFC3339DateTime]
