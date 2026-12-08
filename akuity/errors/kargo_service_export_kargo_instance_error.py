from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

KargoServiceExportKargoInstanceErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _KargoServiceExportKargoInstanceError:
    def map(self, status_code: int, content: bytes) -> KargoServiceExportKargoInstanceErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


kargo_service_export_kargo_instance_error_mapper: Final[
    ErrorMapper[KargoServiceExportKargoInstanceErrorBody]
] = _KargoServiceExportKargoInstanceError()
