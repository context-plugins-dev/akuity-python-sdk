from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_sync_operation_event_details import (
    AkuityArgocdV1SyncOperationEventDetails,
    AkuityArgocdV1SyncOperationEventDetailsDict,
)


class AkuityArgocdV1SyncOperationEvent(SdkBaseModel):
    application_name: Optional[str] = Field(default=UNSET, alias="applicationName")
    count: Optional[int] = UNSET
    details: Optional[AkuityArgocdV1SyncOperationEventDetails] = UNSET
    duration: Optional[int] = UNSET
    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    id: Optional[str] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    last_occurred_timestamp: Optional[str] = Field(default=UNSET, alias="lastOccurredTimestamp")
    result_message: Optional[str] = Field(default=UNSET, alias="resultMessage")
    result_phase: Optional[str] = Field(default=UNSET, alias="resultPhase")
    start_time: Optional[str] = Field(default=UNSET, alias="startTime")


class AkuityArgocdV1SyncOperationEventDict(TypedDict):
    application_name: NotRequired[str]
    count: NotRequired[int]
    details: NotRequired[AkuityArgocdV1SyncOperationEventDetailsDict]
    duration: NotRequired[int]
    end_time: NotRequired[str]
    id: NotRequired[str]
    instance_id: NotRequired[str]
    last_occurred_timestamp: NotRequired[str]
    result_message: NotRequired[str]
    result_phase: NotRequired[str]
    start_time: NotRequired[str]
