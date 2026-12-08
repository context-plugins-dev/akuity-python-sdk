from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_email_config import AkuityOrganizationV1EmailConfig, AkuityOrganizationV1EmailConfigDict
from .akuity_organization_v1_notification_delivery_summary import (
    AkuityOrganizationV1NotificationDeliverySummary,
    AkuityOrganizationV1NotificationDeliverySummaryDict,
)
from .akuity_organization_v1_webhook_config import (
    AkuityOrganizationV1WebhookConfig,
    AkuityOrganizationV1WebhookConfigDict,
)
from .enums.akuity_organization_v1_delivery_method import AkuityOrganizationV1DeliveryMethodOrStr


class AkuityOrganizationV1NotificationConfig(SdkBaseModel):
    delivery_method: Optional[AkuityOrganizationV1DeliveryMethodOrStr] = Field(default=UNSET, alias="deliveryMethod")
    email: Optional[AkuityOrganizationV1EmailConfig] = UNSET
    id: Optional[str] = UNSET
    last_delivery: Optional[AkuityOrganizationV1NotificationDeliverySummary] = Field(
        default=UNSET, alias="lastDelivery"
    )
    name: Optional[str] = UNSET
    webhook: Optional[AkuityOrganizationV1WebhookConfig] = UNSET


class AkuityOrganizationV1NotificationConfigDict(TypedDict):
    delivery_method: NotRequired[AkuityOrganizationV1DeliveryMethodOrStr]
    email: NotRequired[AkuityOrganizationV1EmailConfigDict]
    id: NotRequired[str]
    last_delivery: NotRequired[AkuityOrganizationV1NotificationDeliverySummaryDict]
    name: NotRequired[str]
    webhook: NotRequired[AkuityOrganizationV1WebhookConfigDict]
