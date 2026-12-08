from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_ai_message_context import (
    AkuityOrganizationV1AiMessageContext,
    AkuityOrganizationV1AiMessageContextDict,
)
from .akuity_organization_v1_incident_config import (
    AkuityOrganizationV1IncidentConfig,
    AkuityOrganizationV1IncidentConfigDict,
)
from .akuity_organization_v1_scheduled_task import (
    AkuityOrganizationV1ScheduledTask,
    AkuityOrganizationV1ScheduledTaskDict,
)


class AkuityOrganizationV1UpdateAiConversationRequest(SdkBaseModel):
    contexts: Optional[list[AkuityOrganizationV1AiMessageContext]] = UNSET
    id: Optional[str] = UNSET
    incident: Optional[AkuityOrganizationV1IncidentConfig] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    kargo_instance_id: Optional[str] = Field(default=UNSET, alias="kargoInstanceId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    public: Optional[bool] = UNSET
    scheduled_task: Optional[AkuityOrganizationV1ScheduledTask] = Field(default=UNSET, alias="scheduledTask")
    title: Optional[str] = UNSET


class AkuityOrganizationV1UpdateAiConversationRequestDict(TypedDict):
    contexts: NotRequired[list[AkuityOrganizationV1AiMessageContextDict]]
    id: NotRequired[str]
    incident: NotRequired[AkuityOrganizationV1IncidentConfigDict]
    instance_id: NotRequired[str]
    kargo_instance_id: NotRequired[str]
    organization_id: NotRequired[str]
    public: NotRequired[bool]
    scheduled_task: NotRequired[AkuityOrganizationV1ScheduledTaskDict]
    title: NotRequired[str]
