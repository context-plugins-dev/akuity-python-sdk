from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

KargoServiceUpdateKargoInstanceWorkspace1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _KargoServiceUpdateKargoInstanceWorkspace1Error:
    def map(self, status_code: int, content: bytes) -> KargoServiceUpdateKargoInstanceWorkspace1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


kargo_service_update_kargo_instance_workspace1_error_mapper: Final[
    ErrorMapper[KargoServiceUpdateKargoInstanceWorkspace1ErrorBody]
] = _KargoServiceUpdateKargoInstanceWorkspace1Error()
