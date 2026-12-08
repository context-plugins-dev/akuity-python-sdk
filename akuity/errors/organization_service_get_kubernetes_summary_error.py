from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceGetKubernetesSummaryErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceGetKubernetesSummaryError:
    def map(self, status_code: int, content: bytes) -> OrganizationServiceGetKubernetesSummaryErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_get_kubernetes_summary_error_mapper: Final[
    ErrorMapper[OrganizationServiceGetKubernetesSummaryErrorBody]
] = _OrganizationServiceGetKubernetesSummaryError()
