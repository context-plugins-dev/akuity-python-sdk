from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceSetAiToolApprovalStatus1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceSetAiToolApprovalStatus1Error:
    def map(self, status_code: int, content: bytes) -> OrganizationServiceSetAiToolApprovalStatus1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_set_ai_tool_approval_status1_error_mapper: Final[
    ErrorMapper[OrganizationServiceSetAiToolApprovalStatus1ErrorBody]
] = _OrganizationServiceSetAiToolApprovalStatus1Error()
