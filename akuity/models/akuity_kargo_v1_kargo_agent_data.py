from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.akuity_kargo_v1_kargo_agent_size import AkuityKargoV1KargoAgentSizeOrStr


class AkuityKargoV1KargoAgentData(SdkBaseModel):
    akuity_managed: Optional[bool] = Field(default=UNSET, alias="akuityManaged")
    allowed_job_sa: Optional[list[str]] = Field(default=UNSET, alias="allowedJobSa")
    annotations: Optional[dict[str, str]] = UNSET
    argocd_namespace: Optional[str] = Field(default=UNSET, alias="argocdNamespace")
    auto_upgrade_disabled: Optional[bool] = Field(default=UNSET, alias="autoUpgradeDisabled")
    kustomization: Optional[dict[str, Any]] = UNSET
    labels: Optional[dict[str, str]] = UNSET
    maintenance_mode: Optional[bool] = Field(default=UNSET, alias="maintenanceMode")
    maintenance_mode_expiry: Optional[RFC3339DateTime] = Field(default=UNSET, alias="maintenanceModeExpiry")
    namespace: Optional[str] = UNSET
    remote_argocd: Optional[str] = Field(default=UNSET, alias="remoteArgocd")
    self_managed_argocd_url: Optional[str] = Field(default=UNSET, alias="selfManagedArgocdUrl")
    size: Optional[AkuityKargoV1KargoAgentSizeOrStr] = UNSET
    target_version: Optional[str] = Field(default=UNSET, alias="targetVersion")


class AkuityKargoV1KargoAgentDataDict(TypedDict):
    akuity_managed: NotRequired[bool]
    allowed_job_sa: NotRequired[list[str]]
    annotations: NotRequired[dict[str, str]]
    argocd_namespace: NotRequired[str]
    auto_upgrade_disabled: NotRequired[bool]
    kustomization: NotRequired[dict[str, Any]]
    labels: NotRequired[dict[str, str]]
    maintenance_mode: NotRequired[bool]
    maintenance_mode_expiry: NotRequired[RFC3339DateTime]
    namespace: NotRequired[str]
    remote_argocd: NotRequired[str]
    self_managed_argocd_url: NotRequired[str]
    size: NotRequired[AkuityKargoV1KargoAgentSizeOrStr]
    target_version: NotRequired[str]
