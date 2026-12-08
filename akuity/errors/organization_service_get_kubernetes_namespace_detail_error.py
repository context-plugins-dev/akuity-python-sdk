from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceGetKubernetesNamespaceDetailErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceGetKubernetesNamespaceDetailError:
    def map(self, status_code: int, content: bytes) -> OrganizationServiceGetKubernetesNamespaceDetailErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_get_kubernetes_namespace_detail_error_mapper: Final[
    ErrorMapper[OrganizationServiceGetKubernetesNamespaceDetailErrorBody]
] = _OrganizationServiceGetKubernetesNamespaceDetailError()
