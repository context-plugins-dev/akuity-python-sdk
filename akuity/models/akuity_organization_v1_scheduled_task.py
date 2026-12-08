from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.akuity_organization_v1_scheduled_task_status import AkuityOrganizationV1ScheduledTaskStatusOrStr


class AkuityOrganizationV1ScheduledTask(SdkBaseModel):
    cron_expression: Optional[str] = Field(default=UNSET, alias="cronExpression")
    execution_count: Optional[int] = Field(default=UNSET, alias="executionCount")
    job_description: Optional[str] = Field(default=UNSET, alias="jobDescription")
    last_execution_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastExecutionTime")
    next_execution_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="nextExecutionTime")
    schedule: Optional[str] = UNSET
    scheduled_task_number: Optional[int] = Field(default=UNSET, alias="scheduledTaskNumber")
    slack_channel_names: Optional[list[str]] = Field(default=UNSET, alias="slackChannelNames")
    status: Optional[AkuityOrganizationV1ScheduledTaskStatusOrStr] = UNSET
    title: Optional[str] = UNSET


class AkuityOrganizationV1ScheduledTaskDict(TypedDict):
    cron_expression: NotRequired[str]
    execution_count: NotRequired[int]
    job_description: NotRequired[str]
    last_execution_time: NotRequired[RFC3339DateTime]
    next_execution_time: NotRequired[RFC3339DateTime]
    schedule: NotRequired[str]
    scheduled_task_number: NotRequired[int]
    slack_channel_names: NotRequired[list[str]]
    status: NotRequired[AkuityOrganizationV1ScheduledTaskStatusOrStr]
    title: NotRequired[str]
