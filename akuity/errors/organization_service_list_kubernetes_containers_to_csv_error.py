from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceListKubernetesContainersToCsvErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceListKubernetesContainersToCsvError:
    def map(self, status_code: int, content: bytes) -> OrganizationServiceListKubernetesContainersToCsvErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_list_kubernetes_containers_to_csv_error_mapper: Final[
    ErrorMapper[OrganizationServiceListKubernetesContainersToCsvErrorBody]
] = _OrganizationServiceListKubernetesContainersToCsvError()
