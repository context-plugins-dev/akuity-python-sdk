from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1ScheduledTaskOverview(SdkBaseModel):
    active_task_count: Optional[int] = Field(default=UNSET, alias="activeTaskCount")
    total_task_count: Optional[int] = Field(default=UNSET, alias="totalTaskCount")


class AkuityOrganizationV1ScheduledTaskOverviewDict(TypedDict):
    active_task_count: NotRequired[int]
    total_task_count: NotRequired[int]
