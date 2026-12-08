from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceSpotlightSearchKubernetesResourcesErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceSpotlightSearchKubernetesResourcesError:
    def map(self, status_code: int, content: bytes) -> OrganizationServiceSpotlightSearchKubernetesResourcesErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_spotlight_search_kubernetes_resources_error_mapper: Final[
    ErrorMapper[OrganizationServiceSpotlightSearchKubernetesResourcesErrorBody]
] = _OrganizationServiceSpotlightSearchKubernetesResourcesError()
