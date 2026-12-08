from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

SystemServiceListArgoCdImageUpadterVersionsErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _SystemServiceListArgoCdImageUpadterVersionsError:
    def map(self, status_code: int, content: bytes) -> SystemServiceListArgoCdImageUpadterVersionsErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


system_service_list_argo_cd_image_upadter_versions_error_mapper: Final[
    ErrorMapper[SystemServiceListArgoCdImageUpadterVersionsErrorBody]
] = _SystemServiceListArgoCdImageUpadterVersionsError()
