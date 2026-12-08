from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

KargoServiceRotateInstanceAgentCredentialsErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _KargoServiceRotateInstanceAgentCredentialsError:
    def map(self, status_code: int, content: bytes) -> KargoServiceRotateInstanceAgentCredentialsErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


kargo_service_rotate_instance_agent_credentials_error_mapper: Final[
    ErrorMapper[KargoServiceRotateInstanceAgentCredentialsErrorBody]
] = _KargoServiceRotateInstanceAgentCredentialsError()
