from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

ArgoCdServiceWatchInstanceAddons1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _ArgoCdServiceWatchInstanceAddons1Error:
    def map(self, status_code: int, content: bytes) -> ArgoCdServiceWatchInstanceAddons1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


argo_cd_service_watch_instance_addons1_error_mapper: Final[
    ErrorMapper[ArgoCdServiceWatchInstanceAddons1ErrorBody]
] = _ArgoCdServiceWatchInstanceAddons1Error()
