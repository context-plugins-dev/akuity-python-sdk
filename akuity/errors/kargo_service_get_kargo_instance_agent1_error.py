from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

KargoServiceGetKargoInstanceAgent1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _KargoServiceGetKargoInstanceAgent1Error:
    def map(self, status_code: int, content: bytes) -> KargoServiceGetKargoInstanceAgent1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


kargo_service_get_kargo_instance_agent1_error_mapper: Final[
    ErrorMapper[KargoServiceGetKargoInstanceAgent1ErrorBody]
] = _KargoServiceGetKargoInstanceAgent1Error()
