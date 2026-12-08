from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .akuity_organization_v1_email_notification_delivery_metadata_summary import (
    AkuityOrganizationV1EmailNotificationDeliveryMetadataSummary,
    AkuityOrganizationV1EmailNotificationDeliveryMetadataSummaryDict,
)
from .akuity_organization_v1_webhook_notification_delivery_metadata_summary import (
    AkuityOrganizationV1WebhookNotificationDeliveryMetadataSummary,
    AkuityOrganizationV1WebhookNotificationDeliveryMetadataSummaryDict,
)
from .enums.akuity_organization_v1_notification_delivery_status import (
    AkuityOrganizationV1NotificationDeliveryStatusOrStr,
)


class AkuityOrganizationV1NotificationDeliverySummary(SdkBaseModel):
    delivery_status: Optional[AkuityOrganizationV1NotificationDeliveryStatusOrStr] = Field(
        default=UNSET, alias="deliveryStatus"
    )
    email: Optional[AkuityOrganizationV1EmailNotificationDeliveryMetadataSummary] = UNSET
    event_id: Optional[str] = Field(default=UNSET, alias="eventId")
    event_type: Optional[str] = Field(default=UNSET, alias="eventType")
    id: Optional[str] = UNSET
    initial_delivery_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="initialDeliveryTime")
    redelivered: Optional[bool] = UNSET
    retry_count: Optional[str] = Field(default=UNSET, alias="retryCount")
    webhook: Optional[AkuityOrganizationV1WebhookNotificationDeliveryMetadataSummary] = UNSET


class AkuityOrganizationV1NotificationDeliverySummaryDict(TypedDict):
    delivery_status: NotRequired[AkuityOrganizationV1NotificationDeliveryStatusOrStr]
    email: NotRequired[AkuityOrganizationV1EmailNotificationDeliveryMetadataSummaryDict]
    event_id: NotRequired[str]
    event_type: NotRequired[str]
    id: NotRequired[str]
    initial_delivery_time: NotRequired[RFC3339DateTime]
    redelivered: NotRequired[bool]
    retry_count: NotRequired[str]
    webhook: NotRequired[AkuityOrganizationV1WebhookNotificationDeliveryMetadataSummaryDict]
