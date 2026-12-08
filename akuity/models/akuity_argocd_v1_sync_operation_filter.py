from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1SyncOperationFilter(SdkBaseModel):
    app_name: Optional[list[str]] = Field(default=UNSET, alias="appName")
    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    initiated_by: Optional[list[str]] = Field(default=UNSET, alias="initiatedBy")
    instance_id: Optional[list[str]] = Field(default=UNSET, alias="instanceId")
    instance_names: Optional[list[str]] = Field(default=UNSET, alias="instanceNames")
    labels: Optional[dict[str, str]] = UNSET
    projects: Optional[list[str]] = UNSET
    repo: Optional[list[str]] = UNSET
    start_time: Optional[str] = Field(default=UNSET, alias="startTime")


class AkuityArgocdV1SyncOperationFilterDict(TypedDict):
    app_name: NotRequired[list[str]]
    end_time: NotRequired[str]
    initiated_by: NotRequired[list[str]]
    instance_id: NotRequired[list[str]]
    instance_names: NotRequired[list[str]]
    labels: NotRequired[dict[str, str]]
    projects: NotRequired[list[str]]
    repo: NotRequired[list[str]]
    start_time: NotRequired[str]
