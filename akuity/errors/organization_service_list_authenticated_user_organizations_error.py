from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceListAuthenticatedUserOrganizationsErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceListAuthenticatedUserOrganizationsError:
    def map(self, status_code: int, content: bytes) -> OrganizationServiceListAuthenticatedUserOrganizationsErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_list_authenticated_user_organizations_error_mapper: Final[
    ErrorMapper[OrganizationServiceListAuthenticatedUserOrganizationsErrorBody]
] = _OrganizationServiceListAuthenticatedUserOrganizationsError()
