from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_app_controller_auto_scaling_config import (
    AkuityArgocdV1AppControllerAutoScalingConfig,
    AkuityArgocdV1AppControllerAutoScalingConfigDict,
)
from .akuity_argocd_v1_repo_server_auto_scaling_config import (
    AkuityArgocdV1RepoServerAutoScalingConfig,
    AkuityArgocdV1RepoServerAutoScalingConfigDict,
)


class AkuityArgocdV1AutoScalerConfig(SdkBaseModel):
    application_controller: Optional[AkuityArgocdV1AppControllerAutoScalingConfig] = Field(
        default=UNSET, alias="applicationController"
    )
    repo_server: Optional[AkuityArgocdV1RepoServerAutoScalingConfig] = Field(default=UNSET, alias="repoServer")


class AkuityArgocdV1AutoScalerConfigDict(TypedDict):
    application_controller: NotRequired[AkuityArgocdV1AppControllerAutoScalingConfigDict]
    repo_server: NotRequired[AkuityArgocdV1RepoServerAutoScalingConfigDict]
