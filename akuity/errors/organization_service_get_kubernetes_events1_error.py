from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceGetKubernetesEvents1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceGetKubernetesEvents1Error:
    def map(self, status_code: int, content: bytes) -> OrganizationServiceGetKubernetesEvents1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_get_kubernetes_events1_error_mapper: Final[
    ErrorMapper[OrganizationServiceGetKubernetesEvents1ErrorBody]
] = _OrganizationServiceGetKubernetesEvents1Error()
