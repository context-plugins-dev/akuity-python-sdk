from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

ArgoCdServiceRotateInstanceClusterCredentialsErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _ArgoCdServiceRotateInstanceClusterCredentialsError:
    def map(self, status_code: int, content: bytes) -> ArgoCdServiceRotateInstanceClusterCredentialsErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


argo_cd_service_rotate_instance_cluster_credentials_error_mapper: Final[
    ErrorMapper[ArgoCdServiceRotateInstanceClusterCredentialsErrorBody]
] = _ArgoCdServiceRotateInstanceClusterCredentialsError()
