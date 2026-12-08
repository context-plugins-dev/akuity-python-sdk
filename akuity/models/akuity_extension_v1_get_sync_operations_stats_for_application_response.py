from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_sync_operation_stat import AkuityArgocdV1SyncOperationStat, AkuityArgocdV1SyncOperationStatDict


class AkuityExtensionV1GetSyncOperationsStatsForApplicationResponse(SdkBaseModel):
    sync_operation_stats: Optional[list[AkuityArgocdV1SyncOperationStat]] = Field(
        default=UNSET, alias="syncOperationStats"
    )


class AkuityExtensionV1GetSyncOperationsStatsForApplicationResponseDict(TypedDict):
    sync_operation_stats: NotRequired[list[AkuityArgocdV1SyncOperationStatDict]]
