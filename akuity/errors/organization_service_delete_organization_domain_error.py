from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceDeleteOrganizationDomainErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceDeleteOrganizationDomainError:
    def map(self, status_code: int, content: bytes) -> OrganizationServiceDeleteOrganizationDomainErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_delete_organization_domain_error_mapper: Final[
    ErrorMapper[OrganizationServiceDeleteOrganizationDomainErrorBody]
] = _OrganizationServiceDeleteOrganizationDomainError()
