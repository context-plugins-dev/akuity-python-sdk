from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityTypesStatusReconciliationV1AgentUpdateStatus(str, Enum):
    AGENT_UPDATE_STATUS_UNSPECIFIED = "AGENT_UPDATE_STATUS_UNSPECIFIED"
    AGENT_UPDATE_STATUS_UPDATED = "AGENT_UPDATE_STATUS_UPDATED"
    AGENT_UPDATE_STATUS_IN_PROGRESS = "AGENT_UPDATE_STATUS_IN_PROGRESS"
    AGENT_UPDATE_STATUS_DELAYED = "AGENT_UPDATE_STATUS_DELAYED"

    __str__ = str.__str__


AkuityTypesStatusReconciliationV1AgentUpdateStatusOrStr: TypeAlias = Annotated[
    AkuityTypesStatusReconciliationV1AgentUpdateStatus | str,
    open_enum_validator(AkuityTypesStatusReconciliationV1AgentUpdateStatus),
]
