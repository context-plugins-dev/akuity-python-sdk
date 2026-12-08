from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

ArgoCdServiceGetInstanceNotificationCatalog1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _ArgoCdServiceGetInstanceNotificationCatalog1Error:
    def map(self, status_code: int, content: bytes) -> ArgoCdServiceGetInstanceNotificationCatalog1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


argo_cd_service_get_instance_notification_catalog1_error_mapper: Final[
    ErrorMapper[ArgoCdServiceGetInstanceNotificationCatalog1ErrorBody]
] = _ArgoCdServiceGetInstanceNotificationCatalog1Error()
