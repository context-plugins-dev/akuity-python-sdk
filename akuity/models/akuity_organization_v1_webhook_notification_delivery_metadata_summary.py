from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AkuityOrganizationV1WebhookNotificationDeliveryMetadataSummary(SdkBaseModel):
    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    error: Optional[str] = UNSET
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    status_code: Optional[str] = Field(default=UNSET, alias="statusCode")


class AkuityOrganizationV1WebhookNotificationDeliveryMetadataSummaryDict(TypedDict):
    end_time: NotRequired[RFC3339DateTime]
    error: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    status_code: NotRequired[str]
