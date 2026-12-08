from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

ArgoCdServiceGetInstanceNotificationSettingsErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _ArgoCdServiceGetInstanceNotificationSettingsError:
    def map(self, status_code: int, content: bytes) -> ArgoCdServiceGetInstanceNotificationSettingsErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


argo_cd_service_get_instance_notification_settings_error_mapper: Final[
    ErrorMapper[ArgoCdServiceGetInstanceNotificationSettingsErrorBody]
] = _ArgoCdServiceGetInstanceNotificationSettingsError()
