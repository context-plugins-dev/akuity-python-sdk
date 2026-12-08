from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_system_v1_get_argo_cd_agent_size_spec_response_spec import (
    AkuitySystemV1GetArgoCdAgentSizeSpecResponseSpec,
    AkuitySystemV1GetArgoCdAgentSizeSpecResponseSpecDict,
)


class AkuitySystemV1GetArgoCdAgentSizeSpecResponse(SdkBaseModel):
    large: Optional[AkuitySystemV1GetArgoCdAgentSizeSpecResponseSpec] = UNSET
    medium: Optional[AkuitySystemV1GetArgoCdAgentSizeSpecResponseSpec] = UNSET
    small: Optional[AkuitySystemV1GetArgoCdAgentSizeSpecResponseSpec] = UNSET


class AkuitySystemV1GetArgoCdAgentSizeSpecResponseDict(TypedDict):
    large: NotRequired[AkuitySystemV1GetArgoCdAgentSizeSpecResponseSpecDict]
    medium: NotRequired[AkuitySystemV1GetArgoCdAgentSizeSpecResponseSpecDict]
    small: NotRequired[AkuitySystemV1GetArgoCdAgentSizeSpecResponseSpecDict]
