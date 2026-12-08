from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

OrganizationServiceResolveKubernetesAssistantConversation1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _OrganizationServiceResolveKubernetesAssistantConversation1Error:
    def map(
        self, status_code: int, content: bytes
    ) -> OrganizationServiceResolveKubernetesAssistantConversation1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


organization_service_resolve_kubernetes_assistant_conversation1_error_mapper: Final[
    ErrorMapper[OrganizationServiceResolveKubernetesAssistantConversation1ErrorBody]
] = _OrganizationServiceResolveKubernetesAssistantConversation1Error()
