from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_notification_delivery_detail import (
    AkuityOrganizationV1NotificationDeliveryDetail,
    AkuityOrganizationV1NotificationDeliveryDetailDict,
)


class AkuityOrganizationV1GetNotificationDeliveryHistoryDetailResponse(SdkBaseModel):
    detail: Optional[AkuityOrganizationV1NotificationDeliveryDetail] = UNSET


class AkuityOrganizationV1GetNotificationDeliveryHistoryDetailResponseDict(TypedDict):
    detail: NotRequired[AkuityOrganizationV1NotificationDeliveryDetailDict]
