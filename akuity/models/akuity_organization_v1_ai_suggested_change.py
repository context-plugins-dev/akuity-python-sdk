from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_ai_message_context import (
    AkuityOrganizationV1AiMessageContext,
    AkuityOrganizationV1AiMessageContextDict,
)


class AkuityOrganizationV1AiSuggestedChange(SdkBaseModel):
    applied: Optional[bool] = UNSET
    context: Optional[AkuityOrganizationV1AiMessageContext] = UNSET
    new: Optional[str] = UNSET
    old: Optional[str] = UNSET
    patch: Optional[str] = UNSET


class AkuityOrganizationV1AiSuggestedChangeDict(TypedDict):
    applied: NotRequired[bool]
    context: NotRequired[AkuityOrganizationV1AiMessageContextDict]
    new: NotRequired[str]
    old: NotRequired[str]
    patch: NotRequired[str]
