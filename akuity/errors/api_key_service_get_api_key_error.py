from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

ApiKeyServiceGetApiKeyErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _ApiKeyServiceGetApiKeyError:
    def map(self, status_code: int, content: bytes) -> ApiKeyServiceGetApiKeyErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


api_key_service_get_api_key_error_mapper: Final[
    ErrorMapper[ApiKeyServiceGetApiKeyErrorBody]
] = _ApiKeyServiceGetApiKeyError()
