from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

KargoServiceCreateKargoInstanceAgent1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _KargoServiceCreateKargoInstanceAgent1Error:
    def map(self, status_code: int, content: bytes) -> KargoServiceCreateKargoInstanceAgent1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


kargo_service_create_kargo_instance_agent1_error_mapper: Final[
    ErrorMapper[KargoServiceCreateKargoInstanceAgent1ErrorBody]
] = _KargoServiceCreateKargoInstanceAgent1Error()
