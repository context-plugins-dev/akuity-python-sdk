from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceCreateAiMessage1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceCreateAiMessage1Error:
    def map(self, status_code: int, content: bytes) -> OrganizationServiceCreateAiMessage1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_create_ai_message1_error_mapper: Final[
    ErrorMapper[OrganizationServiceCreateAiMessage1ErrorBody]
] = _OrganizationServiceCreateAiMessage1Error()
