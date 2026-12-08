from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1AiConversationStepStatus(str, Enum):
    AI_CONVERSATION_STEP_STATUS_UNSPECIFIED = "AI_CONVERSATION_STEP_STATUS_UNSPECIFIED"
    AI_CONVERSATION_STEP_STATUS_RUNNING = "AI_CONVERSATION_STEP_STATUS_RUNNING"
    AI_CONVERSATION_STEP_STATUS_FAILED = "AI_CONVERSATION_STEP_STATUS_FAILED"
    AI_CONVERSATION_STEP_STATUS_SUCCEEDED = "AI_CONVERSATION_STEP_STATUS_SUCCEEDED"
    AI_CONVERSATION_STEP_STATUS_PENDING_APPROVAL = "AI_CONVERSATION_STEP_STATUS_PENDING_APPROVAL"

    __str__ = str.__str__


AkuityOrganizationV1AiConversationStepStatusOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1AiConversationStepStatus | str,
    open_enum_validator(AkuityOrganizationV1AiConversationStepStatus),
]
