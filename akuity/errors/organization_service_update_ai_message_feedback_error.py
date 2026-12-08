from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceUpdateAiMessageFeedbackErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceUpdateAiMessageFeedbackError:
    def map(self, status_code: int, content: bytes) -> OrganizationServiceUpdateAiMessageFeedbackErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_update_ai_message_feedback_error_mapper: Final[
    ErrorMapper[OrganizationServiceUpdateAiMessageFeedbackErrorBody]
] = _OrganizationServiceUpdateAiMessageFeedbackError()
