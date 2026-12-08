from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1AiToolApprovalStatus(str, Enum):
    AI_TOOL_APPROVAL_STATUS_UNSPECIFIED = "AI_TOOL_APPROVAL_STATUS_UNSPECIFIED"
    AI_TOOL_APPROVAL_STATUS_APPROVED = "AI_TOOL_APPROVAL_STATUS_APPROVED"
    AI_TOOL_APPROVAL_STATUS_REJECTED = "AI_TOOL_APPROVAL_STATUS_REJECTED"

    __str__ = str.__str__


AkuityOrganizationV1AiToolApprovalStatusOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1AiToolApprovalStatus | str, open_enum_validator(AkuityOrganizationV1AiToolApprovalStatus)
]
