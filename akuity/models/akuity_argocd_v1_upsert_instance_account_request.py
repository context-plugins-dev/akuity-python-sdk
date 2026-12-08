from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_instance_account_capabilities import (
    AkuityArgocdV1InstanceAccountCapabilities,
    AkuityArgocdV1InstanceAccountCapabilitiesDict,
)


class AkuityArgocdV1UpsertInstanceAccountRequest(SdkBaseModel):
    capabilities: Optional[AkuityArgocdV1InstanceAccountCapabilities] = UNSET
    disabled: Optional[bool] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    name: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1UpsertInstanceAccountRequestDict(TypedDict):
    capabilities: NotRequired[AkuityArgocdV1InstanceAccountCapabilitiesDict]
    disabled: NotRequired[bool]
    instance_id: NotRequired[str]
    name: NotRequired[str]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
