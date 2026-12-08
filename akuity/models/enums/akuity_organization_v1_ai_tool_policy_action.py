from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1AiToolPolicyAction(str, Enum):
    AI_TOOL_POLICY_ACTION_UNSPECIFIED = "AI_TOOL_POLICY_ACTION_UNSPECIFIED"
    AI_TOOL_POLICY_ACTION_APPROVE = "AI_TOOL_POLICY_ACTION_APPROVE"
    AI_TOOL_POLICY_ACTION_REQUIRE_APPROVAL = "AI_TOOL_POLICY_ACTION_REQUIRE_APPROVAL"

    __str__ = str.__str__


AkuityOrganizationV1AiToolPolicyActionOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1AiToolPolicyAction | str, open_enum_validator(AkuityOrganizationV1AiToolPolicyAction)
]
