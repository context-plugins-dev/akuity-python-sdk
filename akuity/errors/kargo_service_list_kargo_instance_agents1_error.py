from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

KargoServiceListKargoInstanceAgents1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _KargoServiceListKargoInstanceAgents1Error:
    def map(self, status_code: int, content: bytes) -> KargoServiceListKargoInstanceAgents1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


kargo_service_list_kargo_instance_agents1_error_mapper: Final[
    ErrorMapper[KargoServiceListKargoInstanceAgents1ErrorBody]
] = _KargoServiceListKargoInstanceAgents1Error()
