from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_sync_operation_filter import (
    AkuityArgocdV1SyncOperationFilter,
    AkuityArgocdV1SyncOperationFilterDict,
)
from .enums.akuity_argocd_v1_sync_operation_field import AkuityArgocdV1SyncOperationFieldOrStr


class AkuityArgocdV1GetSyncOperationsEventsRequest(SdkBaseModel):
    field: Optional[AkuityArgocdV1SyncOperationFieldOrStr] = UNSET
    field_like: Optional[str] = Field(default=UNSET, alias="fieldLike")
    filter: Optional[AkuityArgocdV1SyncOperationFilter] = UNSET
    limit: Optional[str] = UNSET
    offset: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")


class AkuityArgocdV1GetSyncOperationsEventsRequestDict(TypedDict):
    field: NotRequired[AkuityArgocdV1SyncOperationFieldOrStr]
    field_like: NotRequired[str]
    filter: NotRequired[AkuityArgocdV1SyncOperationFilterDict]
    limit: NotRequired[str]
    offset: NotRequired[str]
    organization_id: NotRequired[str]
