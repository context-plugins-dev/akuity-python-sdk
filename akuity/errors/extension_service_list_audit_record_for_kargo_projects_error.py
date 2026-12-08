from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

ExtensionServiceListAuditRecordForKargoProjectsErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _ExtensionServiceListAuditRecordForKargoProjectsError:
    def map(self, status_code: int, content: bytes) -> ExtensionServiceListAuditRecordForKargoProjectsErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


extension_service_list_audit_record_for_kargo_projects_error_mapper: Final[
    ErrorMapper[ExtensionServiceListAuditRecordForKargoProjectsErrorBody]
] = _ExtensionServiceListAuditRecordForKargoProjectsError()
