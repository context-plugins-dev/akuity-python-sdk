from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .akuity_argocd_v1_addon_marketplace_status import (
    AkuityArgocdV1AddonMarketplaceStatus,
    AkuityArgocdV1AddonMarketplaceStatusDict,
)
from .akuity_argocd_v1_addon_spec import AkuityArgocdV1AddonSpec, AkuityArgocdV1AddonSpecDict
from .akuity_argocd_v1_addon_status import AkuityArgocdV1AddonStatus, AkuityArgocdV1AddonStatusDict
from .akuity_argocd_v1_status_operation import AkuityArgocdV1StatusOperation, AkuityArgocdV1StatusOperationDict
from .akuity_argocd_v1_status_source_update import (
    AkuityArgocdV1StatusSourceUpdate,
    AkuityArgocdV1StatusSourceUpdateDict,
)


class AkuityArgocdV1Addon(SdkBaseModel):
    addon_marketplace_install_status_info: Optional[AkuityArgocdV1AddonMarketplaceStatus] = Field(
        default=UNSET, alias="addonMarketplaceInstallStatusInfo"
    )
    addon_marketplace_installs_id: Optional[str] = Field(default=UNSET, alias="addonMarketplaceInstallsId")
    delete_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="deleteTime")
    generation: Optional[int] = UNSET
    id: Optional[str] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    repo_id: Optional[str] = Field(default=UNSET, alias="repoId")
    spec: Optional[AkuityArgocdV1AddonSpec] = UNSET
    status: Optional[AkuityArgocdV1AddonStatus] = UNSET
    status_operation: Optional[AkuityArgocdV1StatusOperation] = Field(default=UNSET, alias="statusOperation")
    status_source_update: Optional[AkuityArgocdV1StatusSourceUpdate] = Field(default=UNSET, alias="statusSourceUpdate")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1AddonDict(TypedDict):
    addon_marketplace_install_status_info: NotRequired[AkuityArgocdV1AddonMarketplaceStatusDict]
    addon_marketplace_installs_id: NotRequired[str]
    delete_time: NotRequired[RFC3339DateTime]
    generation: NotRequired[int]
    id: NotRequired[str]
    instance_id: NotRequired[str]
    organization_id: NotRequired[str]
    repo_id: NotRequired[str]
    spec: NotRequired[AkuityArgocdV1AddonSpecDict]
    status: NotRequired[AkuityArgocdV1AddonStatusDict]
    status_operation: NotRequired[AkuityArgocdV1StatusOperationDict]
    status_source_update: NotRequired[AkuityArgocdV1StatusSourceUpdateDict]
    workspace_id: NotRequired[str]
