from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

ArgoCdServiceUpdateInstanceClustersAgentVersion1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _ArgoCdServiceUpdateInstanceClustersAgentVersion1Error:
    def map(self, status_code: int, content: bytes) -> ArgoCdServiceUpdateInstanceClustersAgentVersion1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


argo_cd_service_update_instance_clusters_agent_version1_error_mapper: Final[
    ErrorMapper[ArgoCdServiceUpdateInstanceClustersAgentVersion1ErrorBody]
] = _ArgoCdServiceUpdateInstanceClustersAgentVersion1Error()
