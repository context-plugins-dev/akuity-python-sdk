from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1ResolveKubernetesAssistantConversationResponse(SdkBaseModel):
    state: Optional[str] = UNSET


class AkuityOrganizationV1ResolveKubernetesAssistantConversationResponseDict(TypedDict):
    state: NotRequired[str]
