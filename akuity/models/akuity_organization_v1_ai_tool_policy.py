from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_ai_tool_policy_target import (
    AkuityOrganizationV1AiToolPolicyTarget,
    AkuityOrganizationV1AiToolPolicyTargetDict,
)
from .enums.akuity_organization_v1_ai_tool_policy_action import AkuityOrganizationV1AiToolPolicyActionOrStr


class AkuityOrganizationV1AiToolPolicy(SdkBaseModel):
    action: Optional[AkuityOrganizationV1AiToolPolicyActionOrStr] = UNSET
    target: Optional[AkuityOrganizationV1AiToolPolicyTarget] = UNSET


class AkuityOrganizationV1AiToolPolicyDict(TypedDict):
    action: NotRequired[AkuityOrganizationV1AiToolPolicyActionOrStr]
    target: NotRequired[AkuityOrganizationV1AiToolPolicyTargetDict]
