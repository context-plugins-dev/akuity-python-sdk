from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_application_controller_resources import (
    AkuityArgocdV1ApplicationControllerResources,
    AkuityArgocdV1ApplicationControllerResourcesDict,
)
from .akuity_argocd_v1_repo_server_resources import (
    AkuityArgocdV1RepoServerResources,
    AkuityArgocdV1RepoServerResourcesDict,
)


class AkuityArgocdV1AgentResources(SdkBaseModel):
    application_controller: Optional[AkuityArgocdV1ApplicationControllerResources] = Field(
        default=UNSET, alias="applicationController"
    )
    repo_server: Optional[AkuityArgocdV1RepoServerResources] = Field(default=UNSET, alias="repoServer")


class AkuityArgocdV1AgentResourcesDict(TypedDict):
    application_controller: NotRequired[AkuityArgocdV1ApplicationControllerResourcesDict]
    repo_server: NotRequired[AkuityArgocdV1RepoServerResourcesDict]
