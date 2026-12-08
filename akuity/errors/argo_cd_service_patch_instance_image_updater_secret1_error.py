from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

ArgoCdServicePatchInstanceImageUpdaterSecret1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _ArgoCdServicePatchInstanceImageUpdaterSecret1Error:
    def map(self, status_code: int, content: bytes) -> ArgoCdServicePatchInstanceImageUpdaterSecret1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


argo_cd_service_patch_instance_image_updater_secret1_error_mapper: Final[
    ErrorMapper[ArgoCdServicePatchInstanceImageUpdaterSecret1ErrorBody]
] = _ArgoCdServicePatchInstanceImageUpdaterSecret1Error()
