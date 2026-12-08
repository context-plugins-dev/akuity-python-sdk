from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_ai_tool import AkuityOrganizationV1AiTool, AkuityOrganizationV1AiToolDict


class AkuityOrganizationV1ListAiToolsResponse(SdkBaseModel):
    tools: Optional[list[AkuityOrganizationV1AiTool]] = UNSET


class AkuityOrganizationV1ListAiToolsResponseDict(TypedDict):
    tools: NotRequired[list[AkuityOrganizationV1AiToolDict]]
