from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_notification_delivery import (
    AkuityOrganizationV1NotificationDelivery,
    AkuityOrganizationV1NotificationDeliveryDict,
)


class AkuityOrganizationV1ListNotificationDeliveryHistoryResponse(SdkBaseModel):
    history: Optional[list[AkuityOrganizationV1NotificationDelivery]] = UNSET
    total_history_count: Optional[str] = Field(default=UNSET, alias="totalHistoryCount")


class AkuityOrganizationV1ListNotificationDeliveryHistoryResponseDict(TypedDict):
    history: NotRequired[list[AkuityOrganizationV1NotificationDeliveryDict]]
    total_history_count: NotRequired[str]
