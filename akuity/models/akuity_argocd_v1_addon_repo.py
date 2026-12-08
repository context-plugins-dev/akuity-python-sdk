from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .akuity_argocd_v1_repo_spec import AkuityArgocdV1RepoSpec, AkuityArgocdV1RepoSpecDict
from .akuity_argocd_v1_repo_status import AkuityArgocdV1RepoStatus, AkuityArgocdV1RepoStatusDict


class AkuityArgocdV1AddonRepo(SdkBaseModel):
    delete_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="deleteTime")
    generation: Optional[int] = UNSET
    id: Optional[str] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    spec: Optional[AkuityArgocdV1RepoSpec] = UNSET
    status: Optional[AkuityArgocdV1RepoStatus] = UNSET


class AkuityArgocdV1AddonRepoDict(TypedDict):
    delete_time: NotRequired[RFC3339DateTime]
    generation: NotRequired[int]
    id: NotRequired[str]
    instance_id: NotRequired[str]
    organization_id: NotRequired[str]
    spec: NotRequired[AkuityArgocdV1RepoSpecDict]
    status: NotRequired[AkuityArgocdV1RepoStatusDict]
