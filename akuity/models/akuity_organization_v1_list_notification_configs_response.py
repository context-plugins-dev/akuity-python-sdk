from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_notification_config import (
    AkuityOrganizationV1NotificationConfig,
    AkuityOrganizationV1NotificationConfigDict,
)


class AkuityOrganizationV1ListNotificationConfigsResponse(SdkBaseModel):
    notification_configs: Optional[list[AkuityOrganizationV1NotificationConfig]] = Field(
        default=UNSET, alias="notificationConfigs"
    )


class AkuityOrganizationV1ListNotificationConfigsResponseDict(TypedDict):
    notification_configs: NotRequired[list[AkuityOrganizationV1NotificationConfigDict]]
