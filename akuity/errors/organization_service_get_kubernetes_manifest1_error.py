from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceGetKubernetesManifest1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceGetKubernetesManifest1Error:
    def map(self, status_code: int, content: bytes) -> OrganizationServiceGetKubernetesManifest1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_get_kubernetes_manifest1_error_mapper: Final[
    ErrorMapper[OrganizationServiceGetKubernetesManifest1ErrorBody]
] = _OrganizationServiceGetKubernetesManifest1Error()
