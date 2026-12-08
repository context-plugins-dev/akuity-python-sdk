from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_webhook_notification_filter import (
    AkuityOrganizationV1WebhookNotificationFilter,
    AkuityOrganizationV1WebhookNotificationFilterDict,
)


class AkuityOrganizationV1EmailNotificationUpdatePayload(SdkBaseModel):
    active: Optional[bool] = UNSET
    emails: Optional[list[str]] = UNSET
    filter: Optional[AkuityOrganizationV1WebhookNotificationFilter] = UNSET


class AkuityOrganizationV1EmailNotificationUpdatePayloadDict(TypedDict):
    active: NotRequired[bool]
    emails: NotRequired[list[str]]
    filter: NotRequired[AkuityOrganizationV1WebhookNotificationFilterDict]
