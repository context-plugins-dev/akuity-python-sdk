from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

ArgoCdServicePatchInstanceAddon1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _ArgoCdServicePatchInstanceAddon1Error:
    def map(self, status_code: int, content: bytes) -> ArgoCdServicePatchInstanceAddon1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


argo_cd_service_patch_instance_addon1_error_mapper: Final[
    ErrorMapper[ArgoCdServicePatchInstanceAddon1ErrorBody]
] = _ArgoCdServicePatchInstanceAddon1Error()
