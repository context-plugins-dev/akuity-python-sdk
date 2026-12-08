from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

AuthServiceRefreshAccessTokenErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _AuthServiceRefreshAccessTokenError:
    def map(self, status_code: int, content: bytes) -> AuthServiceRefreshAccessTokenErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


auth_service_refresh_access_token_error_mapper: Final[
    ErrorMapper[AuthServiceRefreshAccessTokenErrorBody]
] = _AuthServiceRefreshAccessTokenError()
