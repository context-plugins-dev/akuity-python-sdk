from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_types_status_reconciliation_v1_status import (
    AkuityTypesStatusReconciliationV1Status,
    AkuityTypesStatusReconciliationV1StatusDict,
)


class AkuityArgocdV1RepoStatus(SdkBaseModel):
    addon_count: Optional[int] = Field(default=UNSET, alias="addonCount")
    last_sync_commit: Optional[str] = Field(default=UNSET, alias="lastSyncCommit")
    last_sync_time: Optional[str] = Field(default=UNSET, alias="lastSyncTime")
    processed_generation: Optional[int] = Field(default=UNSET, alias="processedGeneration")
    reconciliation_status: Optional[AkuityTypesStatusReconciliationV1Status] = Field(
        default=UNSET, alias="reconciliationStatus"
    )


class AkuityArgocdV1RepoStatusDict(TypedDict):
    addon_count: NotRequired[int]
    last_sync_commit: NotRequired[str]
    last_sync_time: NotRequired[str]
    processed_generation: NotRequired[int]
    reconciliation_status: NotRequired[AkuityTypesStatusReconciliationV1StatusDict]
