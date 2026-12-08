from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_assistant_message import (
    AkuityOrganizationV1AssistantMessage,
    AkuityOrganizationV1AssistantMessageDict,
)
from .akuity_organization_v1_resource_id import AkuityOrganizationV1ResourceId, AkuityOrganizationV1ResourceIdDict


class AkuityOrganizationV1GetKubernetesAssistantSuggestionRequest(SdkBaseModel):
    application_name: Optional[str] = Field(default=UNSET, alias="applicationName")
    application_namespace: Optional[str] = Field(default=UNSET, alias="applicationNamespace")
    cluster_id: Optional[str] = Field(default=UNSET, alias="clusterId")
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    messages: Optional[list[AkuityOrganizationV1AssistantMessage]] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    question: Optional[str] = UNSET
    resource: Optional[AkuityOrganizationV1ResourceId] = UNSET
    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    state: Optional[str] = UNSET


class AkuityOrganizationV1GetKubernetesAssistantSuggestionRequestDict(TypedDict):
    application_name: NotRequired[str]
    application_namespace: NotRequired[str]
    cluster_id: NotRequired[str]
    instance_id: NotRequired[str]
    messages: NotRequired[list[AkuityOrganizationV1AssistantMessageDict]]
    organization_id: NotRequired[str]
    question: NotRequired[str]
    resource: NotRequired[AkuityOrganizationV1ResourceIdDict]
    resource_id: NotRequired[str]
    state: NotRequired[str]
