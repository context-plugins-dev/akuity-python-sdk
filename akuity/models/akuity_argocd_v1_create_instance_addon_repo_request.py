from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_repo_spec import AkuityArgocdV1RepoSpec, AkuityArgocdV1RepoSpecDict


class AkuityArgocdV1CreateInstanceAddonRepoRequest(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    spec: Optional[AkuityArgocdV1RepoSpec] = UNSET
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1CreateInstanceAddonRepoRequestDict(TypedDict):
    instance_id: NotRequired[str]
    organization_id: NotRequired[str]
    spec: NotRequired[AkuityArgocdV1RepoSpecDict]
    workspace_id: NotRequired[str]
