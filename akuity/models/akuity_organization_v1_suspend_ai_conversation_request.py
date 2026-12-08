from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1SuspendAiConversationRequest(SdkBaseModel):
    id: Optional[str] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    kargo_instance_id: Optional[str] = Field(default=UNSET, alias="kargoInstanceId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")


class AkuityOrganizationV1SuspendAiConversationRequestDict(TypedDict):
    id: NotRequired[str]
    instance_id: NotRequired[str]
    kargo_instance_id: NotRequired[str]
    organization_id: NotRequired[str]
