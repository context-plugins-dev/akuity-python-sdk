from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

ArgoCdServiceGetInstanceAppsetSecretErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _ArgoCdServiceGetInstanceAppsetSecretError:
    def map(self, status_code: int, content: bytes) -> ArgoCdServiceGetInstanceAppsetSecretErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


argo_cd_service_get_instance_appset_secret_error_mapper: Final[
    ErrorMapper[ArgoCdServiceGetInstanceAppsetSecretErrorBody]
] = _ArgoCdServiceGetInstanceAppsetSecretError()
