from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1NotificationDeliveryStatus(str, Enum):
    NOTIFICATION_DELIVERY_STATUS_UNSPECIFIED = "NOTIFICATION_DELIVERY_STATUS_UNSPECIFIED"
    NOTIFICATION_DELIVERY_STATUS_SUCCESS = "NOTIFICATION_DELIVERY_STATUS_SUCCESS"
    NOTIFICATION_DELIVERY_STATUS_FAILURE = "NOTIFICATION_DELIVERY_STATUS_FAILURE"

    __str__ = str.__str__


AkuityOrganizationV1NotificationDeliveryStatusOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1NotificationDeliveryStatus | str,
    open_enum_validator(AkuityOrganizationV1NotificationDeliveryStatus),
]
