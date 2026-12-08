from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_notification_config import (
    AkuityOrganizationV1NotificationConfig,
    AkuityOrganizationV1NotificationConfigDict,
)


class AkuityOrganizationV1UpdateNotificationConfigResponse(SdkBaseModel):
    notification_config: Optional[AkuityOrganizationV1NotificationConfig] = Field(
        default=UNSET, alias="notificationConfig"
    )


class AkuityOrganizationV1UpdateNotificationConfigResponseDict(TypedDict):
    notification_config: NotRequired[AkuityOrganizationV1NotificationConfigDict]
