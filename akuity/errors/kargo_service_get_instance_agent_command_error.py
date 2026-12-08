from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

KargoServiceGetInstanceAgentCommandErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _KargoServiceGetInstanceAgentCommandError:
    def map(self, status_code: int, content: bytes) -> KargoServiceGetInstanceAgentCommandErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


kargo_service_get_instance_agent_command_error_mapper: Final[
    ErrorMapper[KargoServiceGetInstanceAgentCommandErrorBody]
] = _KargoServiceGetInstanceAgentCommandError()
