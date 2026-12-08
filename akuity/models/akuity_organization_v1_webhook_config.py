from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_webhook_notification_filter import (
    AkuityOrganizationV1WebhookNotificationFilter,
    AkuityOrganizationV1WebhookNotificationFilterDict,
)


class AkuityOrganizationV1WebhookConfig(SdkBaseModel):
    active: Optional[bool] = UNSET
    events: Optional[list[str]] = UNSET
    filter: Optional[AkuityOrganizationV1WebhookNotificationFilter] = UNSET
    secret: Optional[str] = UNSET
    url: Optional[str] = UNSET


class AkuityOrganizationV1WebhookConfigDict(TypedDict):
    active: NotRequired[bool]
    events: NotRequired[list[str]]
    filter: NotRequired[AkuityOrganizationV1WebhookNotificationFilterDict]
    secret: NotRequired[str]
    url: NotRequired[str]
