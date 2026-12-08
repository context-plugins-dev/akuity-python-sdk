from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

AuthServiceGetDeviceTokenErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _AuthServiceGetDeviceTokenError:
    def map(self, status_code: int, content: bytes) -> AuthServiceGetDeviceTokenErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


auth_service_get_device_token_error_mapper: Final[
    ErrorMapper[AuthServiceGetDeviceTokenErrorBody]
] = _AuthServiceGetDeviceTokenError()
