from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

SystemServiceGetKargoAgentSizeSpecErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _SystemServiceGetKargoAgentSizeSpecError:
    def map(self, status_code: int, content: bytes) -> SystemServiceGetKargoAgentSizeSpecErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


system_service_get_kargo_agent_size_spec_error_mapper: Final[
    ErrorMapper[SystemServiceGetKargoAgentSizeSpecErrorBody]
] = _SystemServiceGetKargoAgentSizeSpecError()
