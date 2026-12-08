from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

ArgoCdServiceUpdateInstanceClusterSupportAccess1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _ArgoCdServiceUpdateInstanceClusterSupportAccess1Error:
    def map(self, status_code: int, content: bytes) -> ArgoCdServiceUpdateInstanceClusterSupportAccess1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


argo_cd_service_update_instance_cluster_support_access1_error_mapper: Final[
    ErrorMapper[ArgoCdServiceUpdateInstanceClusterSupportAccess1ErrorBody]
] = _ArgoCdServiceUpdateInstanceClusterSupportAccess1Error()
