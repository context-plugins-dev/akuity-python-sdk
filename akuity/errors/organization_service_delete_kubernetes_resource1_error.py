from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceDeleteKubernetesResource1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceDeleteKubernetesResource1Error:
    def map(self, status_code: int, content: bytes) -> OrganizationServiceDeleteKubernetesResource1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_delete_kubernetes_resource1_error_mapper: Final[
    ErrorMapper[OrganizationServiceDeleteKubernetesResource1ErrorBody]
] = _OrganizationServiceDeleteKubernetesResource1Error()
