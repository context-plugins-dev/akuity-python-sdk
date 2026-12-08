from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AkuityOrganizationV1EmailNotificationDeliveryMetadataSummary(SdkBaseModel):
    attempt_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="attemptTime")
    error: Optional[str] = UNSET
    target_email_address: Optional[str] = Field(default=UNSET, alias="targetEmailAddress")


class AkuityOrganizationV1EmailNotificationDeliveryMetadataSummaryDict(TypedDict):
    attempt_time: NotRequired[RFC3339DateTime]
    error: NotRequired[str]
    target_email_address: NotRequired[str]
