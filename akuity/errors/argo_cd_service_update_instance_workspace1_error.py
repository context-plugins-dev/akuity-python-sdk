from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

ArgoCdServiceUpdateInstanceWorkspace1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _ArgoCdServiceUpdateInstanceWorkspace1Error:
    def map(self, status_code: int, content: bytes) -> ArgoCdServiceUpdateInstanceWorkspace1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


argo_cd_service_update_instance_workspace1_error_mapper: Final[
    ErrorMapper[ArgoCdServiceUpdateInstanceWorkspace1ErrorBody]
] = _ArgoCdServiceUpdateInstanceWorkspace1Error()
