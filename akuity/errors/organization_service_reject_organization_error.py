from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceRejectOrganizationErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceRejectOrganizationError:
    def map(self, status_code: int, content: bytes) -> OrganizationServiceRejectOrganizationErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_reject_organization_error_mapper: Final[
    ErrorMapper[OrganizationServiceRejectOrganizationErrorBody]
] = _OrganizationServiceRejectOrganizationError()
