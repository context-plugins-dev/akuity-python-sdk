from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_email_notification_update_payload import (
    AkuityOrganizationV1EmailNotificationUpdatePayload,
    AkuityOrganizationV1EmailNotificationUpdatePayloadDict,
)
from .akuity_organization_v1_webhook_notification_update_payload import (
    AkuityOrganizationV1WebhookNotificationUpdatePayload,
    AkuityOrganizationV1WebhookNotificationUpdatePayloadDict,
)


class AkuityOrganizationV1UpdateNotificationConfigRequest(SdkBaseModel):
    email: Optional[AkuityOrganizationV1EmailNotificationUpdatePayload] = UNSET
    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    webhook: Optional[AkuityOrganizationV1WebhookNotificationUpdatePayload] = UNSET


class AkuityOrganizationV1UpdateNotificationConfigRequestDict(TypedDict):
    email: NotRequired[AkuityOrganizationV1EmailNotificationUpdatePayloadDict]
    id: NotRequired[str]
    name: NotRequired[str]
    organization_id: NotRequired[str]
    webhook: NotRequired[AkuityOrganizationV1WebhookNotificationUpdatePayloadDict]
