from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_chart_dependency import AkuityArgocdV1ChartDependency, AkuityArgocdV1ChartDependencyDict


class AkuityArgocdV1UpdateAddonMarketplaceInstallRequest(SdkBaseModel):
    dependencies: Optional[list[AkuityArgocdV1ChartDependency]] = UNSET
    force: Optional[bool] = UNSET
    id: Optional[str] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    refresh: Optional[bool] = UNSET
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1UpdateAddonMarketplaceInstallRequestDict(TypedDict):
    dependencies: NotRequired[list[AkuityArgocdV1ChartDependencyDict]]
    force: NotRequired[bool]
    id: NotRequired[str]
    instance_id: NotRequired[str]
    organization_id: NotRequired[str]
    refresh: NotRequired[bool]
    workspace_id: NotRequired[str]
