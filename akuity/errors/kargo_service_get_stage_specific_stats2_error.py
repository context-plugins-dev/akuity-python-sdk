from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

KargoServiceGetStageSpecificStats2ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _KargoServiceGetStageSpecificStats2Error:
    def map(self, status_code: int, content: bytes) -> KargoServiceGetStageSpecificStats2ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


kargo_service_get_stage_specific_stats2_error_mapper: Final[
    ErrorMapper[KargoServiceGetStageSpecificStats2ErrorBody]
] = _KargoServiceGetStageSpecificStats2Error()
