from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_sync_operation_filter import (
    AkuityArgocdV1SyncOperationFilter,
    AkuityArgocdV1SyncOperationFilterDict,
)
from .enums.akuity_argocd_v1_sync_operation_group_field import AkuityArgocdV1SyncOperationGroupFieldOrStr
from .enums.akuity_types_misc_v1_group_by_interval import AkuityTypesMiscV1GroupByIntervalOrStr


class AkuityExtensionV1GetSyncOperationsStatsForApplicationRequest(SdkBaseModel):
    filter: Optional[AkuityArgocdV1SyncOperationFilter] = UNSET
    group_by_field: Optional[AkuityArgocdV1SyncOperationGroupFieldOrStr] = Field(default=UNSET, alias="groupByField")
    interval: Optional[AkuityTypesMiscV1GroupByIntervalOrStr] = UNSET


class AkuityExtensionV1GetSyncOperationsStatsForApplicationRequestDict(TypedDict):
    filter: NotRequired[AkuityArgocdV1SyncOperationFilterDict]
    group_by_field: NotRequired[AkuityArgocdV1SyncOperationGroupFieldOrStr]
    interval: NotRequired[AkuityTypesMiscV1GroupByIntervalOrStr]
