from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_email_notification_create_payload import (
    AkuityOrganizationV1EmailNotificationCreatePayload,
    AkuityOrganizationV1EmailNotificationCreatePayloadDict,
)
from .akuity_organization_v1_webhook_notification_create_payload import (
    AkuityOrganizationV1WebhookNotificationCreatePayload,
    AkuityOrganizationV1WebhookNotificationCreatePayloadDict,
)


class AkuityOrganizationV1CreateNotificationConfigRequest(SdkBaseModel):
    email: Optional[AkuityOrganizationV1EmailNotificationCreatePayload] = UNSET
    name: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    webhook: Optional[AkuityOrganizationV1WebhookNotificationCreatePayload] = UNSET


class AkuityOrganizationV1CreateNotificationConfigRequestDict(TypedDict):
    email: NotRequired[AkuityOrganizationV1EmailNotificationCreatePayloadDict]
    name: NotRequired[str]
    organization_id: NotRequired[str]
    webhook: NotRequired[AkuityOrganizationV1WebhookNotificationCreatePayloadDict]
