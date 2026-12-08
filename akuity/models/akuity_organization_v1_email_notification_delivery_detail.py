from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_email_notification_delivery_metadata import (
    AkuityOrganizationV1EmailNotificationDeliveryMetadata,
    AkuityOrganizationV1EmailNotificationDeliveryMetadataDict,
)


class AkuityOrganizationV1EmailNotificationDeliveryDetail(SdkBaseModel):
    email: Optional[list[AkuityOrganizationV1EmailNotificationDeliveryMetadata]] = UNSET


class AkuityOrganizationV1EmailNotificationDeliveryDetailDict(TypedDict):
    email: NotRequired[list[AkuityOrganizationV1EmailNotificationDeliveryMetadataDict]]
