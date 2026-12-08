from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_addon_health_status import AkuityArgocdV1AddonHealthStatus, AkuityArgocdV1AddonHealthStatusDict
from .akuity_argocd_v1_applications_health import AkuityArgocdV1ApplicationsHealth, AkuityArgocdV1ApplicationsHealthDict
from .akuity_argocd_v1_applications_sync_status import (
    AkuityArgocdV1ApplicationsSyncStatus,
    AkuityArgocdV1ApplicationsSyncStatusDict,
)
from .akuity_argocd_v1_source_update_result import (
    AkuityArgocdV1SourceUpdateResult,
    AkuityArgocdV1SourceUpdateResultDict,
)
from .akuity_types_status_reconciliation_v1_status import (
    AkuityTypesStatusReconciliationV1Status,
    AkuityTypesStatusReconciliationV1StatusDict,
)


class AkuityArgocdV1AddonStatus(SdkBaseModel):
    cluster_count: Optional[int] = Field(default=UNSET, alias="clusterCount")
    cluster_overrides: Optional[dict[str, AkuityArgocdV1AddonHealthStatus]] = Field(
        default=UNSET, alias="clusterOverrides"
    )
    env_overrides: Optional[dict[str, AkuityArgocdV1AddonHealthStatus]] = Field(default=UNSET, alias="envOverrides")
    has_error: Optional[bool] = Field(default=UNSET, alias="hasError")
    health: Optional[AkuityArgocdV1ApplicationsHealth] = UNSET
    last_source_update_status: Optional[AkuityArgocdV1SourceUpdateResult] = Field(
        default=UNSET, alias="lastSourceUpdateStatus"
    )
    last_sync_commit: Optional[str] = Field(default=UNSET, alias="lastSyncCommit")
    last_sync_time: Optional[str] = Field(default=UNSET, alias="lastSyncTime")
    processed_generation: Optional[int] = Field(default=UNSET, alias="processedGeneration")
    reconciliation_status: Optional[AkuityTypesStatusReconciliationV1Status] = Field(
        default=UNSET, alias="reconciliationStatus"
    )
    sync_status: Optional[AkuityArgocdV1ApplicationsSyncStatus] = Field(default=UNSET, alias="syncStatus")


class AkuityArgocdV1AddonStatusDict(TypedDict):
    cluster_count: NotRequired[int]
    cluster_overrides: NotRequired[dict[str, AkuityArgocdV1AddonHealthStatusDict]]
    env_overrides: NotRequired[dict[str, AkuityArgocdV1AddonHealthStatusDict]]
    has_error: NotRequired[bool]
    health: NotRequired[AkuityArgocdV1ApplicationsHealthDict]
    last_source_update_status: NotRequired[AkuityArgocdV1SourceUpdateResultDict]
    last_sync_commit: NotRequired[str]
    last_sync_time: NotRequired[str]
    processed_generation: NotRequired[int]
    reconciliation_status: NotRequired[AkuityTypesStatusReconciliationV1StatusDict]
    sync_status: NotRequired[AkuityArgocdV1ApplicationsSyncStatusDict]
