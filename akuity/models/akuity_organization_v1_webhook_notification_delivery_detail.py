from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_webhook_notification_delivery_metadata import (
    AkuityOrganizationV1WebhookNotificationDeliveryMetadata,
    AkuityOrganizationV1WebhookNotificationDeliveryMetadataDict,
)


class AkuityOrganizationV1WebhookNotificationDeliveryDetail(SdkBaseModel):
    webhook: Optional[list[AkuityOrganizationV1WebhookNotificationDeliveryMetadata]] = UNSET


class AkuityOrganizationV1WebhookNotificationDeliveryDetailDict(TypedDict):
    webhook: NotRequired[list[AkuityOrganizationV1WebhookNotificationDeliveryMetadataDict]]
