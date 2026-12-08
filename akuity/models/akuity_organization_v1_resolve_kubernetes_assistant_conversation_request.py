from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1ResolveKubernetesAssistantConversationRequest(SdkBaseModel):
    cluster_id: Optional[str] = Field(default=UNSET, alias="clusterId")
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    resolved: Optional[bool] = UNSET
    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    state: Optional[str] = UNSET


class AkuityOrganizationV1ResolveKubernetesAssistantConversationRequestDict(TypedDict):
    cluster_id: NotRequired[str]
    instance_id: NotRequired[str]
    organization_id: NotRequired[str]
    resolved: NotRequired[bool]
    resource_id: NotRequired[str]
    state: NotRequired[str]
