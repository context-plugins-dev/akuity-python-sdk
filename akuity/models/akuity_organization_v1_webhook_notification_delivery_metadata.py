from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AkuityOrganizationV1WebhookNotificationDeliveryMetadata(SdkBaseModel):
    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    error: Optional[str] = UNSET
    request: Optional[str] = UNSET
    request_headers: Optional[dict[str, str]] = Field(default=UNSET, alias="requestHeaders")
    response: Optional[str] = UNSET
    response_headers: Optional[dict[str, str]] = Field(default=UNSET, alias="responseHeaders")
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    status_code: Optional[str] = Field(default=UNSET, alias="statusCode")


class AkuityOrganizationV1WebhookNotificationDeliveryMetadataDict(TypedDict):
    end_time: NotRequired[RFC3339DateTime]
    error: NotRequired[str]
    request: NotRequired[str]
    request_headers: NotRequired[dict[str, str]]
    response: NotRequired[str]
    response_headers: NotRequired[dict[str, str]]
    start_time: NotRequired[RFC3339DateTime]
    status_code: NotRequired[str]
