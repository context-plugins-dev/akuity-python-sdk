from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

ArgoCdServiceGetInstanceClusterCommandErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _ArgoCdServiceGetInstanceClusterCommandError:
    def map(self, status_code: int, content: bytes) -> ArgoCdServiceGetInstanceClusterCommandErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


argo_cd_service_get_instance_cluster_command_error_mapper: Final[
    ErrorMapper[ArgoCdServiceGetInstanceClusterCommandErrorBody]
] = _ArgoCdServiceGetInstanceClusterCommandError()
