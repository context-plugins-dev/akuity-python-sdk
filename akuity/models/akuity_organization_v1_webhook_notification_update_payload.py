from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_webhook_notification_filter import (
    AkuityOrganizationV1WebhookNotificationFilter,
    AkuityOrganizationV1WebhookNotificationFilterDict,
)


class AkuityOrganizationV1WebhookNotificationUpdatePayload(SdkBaseModel):
    active: Optional[bool] = UNSET
    events: Optional[list[str]] = UNSET
    filter: Optional[AkuityOrganizationV1WebhookNotificationFilter] = UNSET
    secret: Optional[str] = UNSET
    url: Optional[str] = UNSET
    use_previous_secret: Optional[bool] = Field(default=UNSET, alias="usePreviousSecret")


class AkuityOrganizationV1WebhookNotificationUpdatePayloadDict(TypedDict):
    active: NotRequired[bool]
    events: NotRequired[list[str]]
    filter: NotRequired[AkuityOrganizationV1WebhookNotificationFilterDict]
    secret: NotRequired[str]
    url: NotRequired[str]
    use_previous_secret: NotRequired[bool]
