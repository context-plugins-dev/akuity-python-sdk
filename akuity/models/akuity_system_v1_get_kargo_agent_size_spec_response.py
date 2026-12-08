from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_system_v1_get_kargo_agent_size_spec_response_spec import (
    AkuitySystemV1GetKargoAgentSizeSpecResponseSpec,
    AkuitySystemV1GetKargoAgentSizeSpecResponseSpecDict,
)


class AkuitySystemV1GetKargoAgentSizeSpecResponse(SdkBaseModel):
    large: Optional[AkuitySystemV1GetKargoAgentSizeSpecResponseSpec] = UNSET
    medium: Optional[AkuitySystemV1GetKargoAgentSizeSpecResponseSpec] = UNSET
    small: Optional[AkuitySystemV1GetKargoAgentSizeSpecResponseSpec] = UNSET


class AkuitySystemV1GetKargoAgentSizeSpecResponseDict(TypedDict):
    large: NotRequired[AkuitySystemV1GetKargoAgentSizeSpecResponseSpecDict]
    medium: NotRequired[AkuitySystemV1GetKargoAgentSizeSpecResponseSpecDict]
    small: NotRequired[AkuitySystemV1GetKargoAgentSizeSpecResponseSpecDict]
