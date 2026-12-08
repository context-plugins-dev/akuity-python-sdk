from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceUpdateTeamErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceUpdateTeamError:
    def map(self, status_code: int, content: bytes) -> OrganizationServiceUpdateTeamErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_update_team_error_mapper: Final[
    ErrorMapper[OrganizationServiceUpdateTeamErrorBody]
] = _OrganizationServiceUpdateTeamError()
