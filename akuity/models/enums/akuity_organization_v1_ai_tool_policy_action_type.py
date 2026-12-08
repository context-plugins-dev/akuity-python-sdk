from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1AiToolPolicyActionType(str, Enum):
    AI_TOOL_POLICY_ACTION_TYPE_UNSPECIFIED = "AI_TOOL_POLICY_ACTION_TYPE_UNSPECIFIED"
    AI_TOOL_POLICY_ACTION_TYPE_MUTABLE = "AI_TOOL_POLICY_ACTION_TYPE_MUTABLE"
    AI_TOOL_POLICY_ACTION_TYPE_READONLY = "AI_TOOL_POLICY_ACTION_TYPE_READONLY"

    __str__ = str.__str__


AkuityOrganizationV1AiToolPolicyActionTypeOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1AiToolPolicyActionType | str, open_enum_validator(AkuityOrganizationV1AiToolPolicyActionType)
]
