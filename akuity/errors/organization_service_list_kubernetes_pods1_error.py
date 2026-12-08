from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceListKubernetesPods1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceListKubernetesPods1Error:
    def map(self, status_code: int, content: bytes) -> OrganizationServiceListKubernetesPods1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_list_kubernetes_pods1_error_mapper: Final[
    ErrorMapper[OrganizationServiceListKubernetesPods1ErrorBody]
] = _OrganizationServiceListKubernetesPods1Error()
