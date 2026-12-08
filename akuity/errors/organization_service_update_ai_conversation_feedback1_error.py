from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceUpdateAiConversationFeedback1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceUpdateAiConversationFeedback1Error:
    def map(self, status_code: int, content: bytes) -> OrganizationServiceUpdateAiConversationFeedback1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_update_ai_conversation_feedback1_error_mapper: Final[
    ErrorMapper[OrganizationServiceUpdateAiConversationFeedback1ErrorBody]
] = _OrganizationServiceUpdateAiConversationFeedback1Error()
