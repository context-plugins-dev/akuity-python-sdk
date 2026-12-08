from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

KargoServiceGetKargoInstance1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _KargoServiceGetKargoInstance1Error:
    def map(self, status_code: int, content: bytes) -> KargoServiceGetKargoInstance1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


kargo_service_get_kargo_instance1_error_mapper: Final[
    ErrorMapper[KargoServiceGetKargoInstance1ErrorBody]
] = _KargoServiceGetKargoInstance1Error()
