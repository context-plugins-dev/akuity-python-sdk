from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

ArgoCdServiceCreateInstanceCluster1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _ArgoCdServiceCreateInstanceCluster1Error:
    def map(self, status_code: int, content: bytes) -> ArgoCdServiceCreateInstanceCluster1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


argo_cd_service_create_instance_cluster1_error_mapper: Final[
    ErrorMapper[ArgoCdServiceCreateInstanceCluster1ErrorBody]
] = _ArgoCdServiceCreateInstanceCluster1Error()
