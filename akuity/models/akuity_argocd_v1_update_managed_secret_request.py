from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_managed_secret import AkuityArgocdV1ManagedSecret, AkuityArgocdV1ManagedSecretDict


class AkuityArgocdV1UpdateManagedSecretRequest(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    managed_secret: Optional[AkuityArgocdV1ManagedSecret] = Field(default=UNSET, alias="managedSecret")
    managed_secret_data: Optional[dict[str, str]] = Field(default=UNSET, alias="managedSecretData")
    name: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1UpdateManagedSecretRequestDict(TypedDict):
    instance_id: NotRequired[str]
    managed_secret: NotRequired[AkuityArgocdV1ManagedSecretDict]
    managed_secret_data: NotRequired[dict[str, str]]
    name: NotRequired[str]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
