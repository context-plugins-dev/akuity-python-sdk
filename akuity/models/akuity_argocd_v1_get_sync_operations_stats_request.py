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


class AkuityArgocdV1GetSyncOperationsStatsRequest(SdkBaseModel):
    filter: Optional[AkuityArgocdV1SyncOperationFilter] = UNSET
    group_by_field: Optional[AkuityArgocdV1SyncOperationGroupFieldOrStr] = Field(default=UNSET, alias="groupByField")
    group_by_label_field: Optional[str] = Field(default=UNSET, alias="groupByLabelField")
    interval: Optional[AkuityTypesMiscV1GroupByIntervalOrStr] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")


class AkuityArgocdV1GetSyncOperationsStatsRequestDict(TypedDict):
    filter: NotRequired[AkuityArgocdV1SyncOperationFilterDict]
    group_by_field: NotRequired[AkuityArgocdV1SyncOperationGroupFieldOrStr]
    group_by_label_field: NotRequired[str]
    interval: NotRequired[AkuityTypesMiscV1GroupByIntervalOrStr]
    organization_id: NotRequired[str]
