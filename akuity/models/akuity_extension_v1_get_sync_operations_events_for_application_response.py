from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_sync_operation_event import (
    AkuityArgocdV1SyncOperationEvent,
    AkuityArgocdV1SyncOperationEventDict,
)


class AkuityExtensionV1GetSyncOperationsEventsForApplicationResponse(SdkBaseModel):
    count: Optional[str] = UNSET
    field_result: Optional[list[str]] = Field(default=UNSET, alias="fieldResult")
    sync_operation_events: Optional[list[AkuityArgocdV1SyncOperationEvent]] = Field(
        default=UNSET, alias="syncOperationEvents"
    )


class AkuityExtensionV1GetSyncOperationsEventsForApplicationResponseDict(TypedDict):
    count: NotRequired[str]
    field_result: NotRequired[list[str]]
    sync_operation_events: NotRequired[list[AkuityArgocdV1SyncOperationEventDict]]
