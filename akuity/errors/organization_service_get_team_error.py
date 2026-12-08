from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceGetTeamErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceGetTeamError:
    def map(self, status_code: int, content: bytes) -> OrganizationServiceGetTeamErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_get_team_error_mapper: Final[
    ErrorMapper[OrganizationServiceGetTeamErrorBody]
] = _OrganizationServiceGetTeamError()
