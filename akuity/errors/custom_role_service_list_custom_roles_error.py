from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

CustomRoleServiceListCustomRolesErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _CustomRoleServiceListCustomRolesError:
    def map(self, status_code: int, content: bytes) -> CustomRoleServiceListCustomRolesErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


custom_role_service_list_custom_roles_error_mapper: Final[
    ErrorMapper[CustomRoleServiceListCustomRolesErrorBody]
] = _CustomRoleServiceListCustomRolesError()
