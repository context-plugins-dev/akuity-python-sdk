from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceListKubernetesTimelineResources1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceListKubernetesTimelineResources1Error:
    def map(self, status_code: int, content: bytes) -> OrganizationServiceListKubernetesTimelineResources1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_list_kubernetes_timeline_resources1_error_mapper: Final[
    ErrorMapper[OrganizationServiceListKubernetesTimelineResources1ErrorBody]
] = _OrganizationServiceListKubernetesTimelineResources1Error()
