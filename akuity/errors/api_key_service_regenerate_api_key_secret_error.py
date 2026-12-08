from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

ApiKeyServiceRegenerateApiKeySecretErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _ApiKeyServiceRegenerateApiKeySecretError:
    def map(self, status_code: int, content: bytes) -> ApiKeyServiceRegenerateApiKeySecretErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


api_key_service_regenerate_api_key_secret_error_mapper: Final[
    ErrorMapper[ApiKeyServiceRegenerateApiKeySecretErrorBody]
] = _ApiKeyServiceRegenerateApiKeySecretError()
