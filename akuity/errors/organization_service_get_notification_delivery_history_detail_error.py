from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceGetNotificationDeliveryHistoryDetailErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceGetNotificationDeliveryHistoryDetailError:
    def map(self, status_code: int, content: bytes) -> OrganizationServiceGetNotificationDeliveryHistoryDetailErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_get_notification_delivery_history_detail_error_mapper: Final[
    ErrorMapper[OrganizationServiceGetNotificationDeliveryHistoryDetailErrorBody]
] = _OrganizationServiceGetNotificationDeliveryHistoryDetailError()
