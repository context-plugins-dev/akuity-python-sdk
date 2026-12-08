from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceGetAuditLogsErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceGetAuditLogsError:
    def map(self, status_code: int, content: bytes) -> OrganizationServiceGetAuditLogsErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_get_audit_logs_error_mapper: Final[
    ErrorMapper[OrganizationServiceGetAuditLogsErrorBody]
] = _OrganizationServiceGetAuditLogsError()
