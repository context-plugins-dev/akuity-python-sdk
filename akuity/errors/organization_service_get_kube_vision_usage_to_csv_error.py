from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceGetKubeVisionUsageToCsvErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceGetKubeVisionUsageToCsvError:
    def map(self, status_code: int, content: bytes) -> OrganizationServiceGetKubeVisionUsageToCsvErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_get_kube_vision_usage_to_csv_error_mapper: Final[
    ErrorMapper[OrganizationServiceGetKubeVisionUsageToCsvErrorBody]
] = _OrganizationServiceGetKubeVisionUsageToCsvError()
