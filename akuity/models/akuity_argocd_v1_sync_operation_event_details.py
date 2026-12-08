from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_operation_initiator import AkuityArgocdV1OperationInitiator, AkuityArgocdV1OperationInitiatorDict


class AkuityArgocdV1SyncOperationEventDetails(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="dryRun")
    initiated_by: Optional[AkuityArgocdV1OperationInitiator] = Field(default=UNSET, alias="initiatedBy")
    labels: Optional[dict[str, str]] = UNSET
    project: Optional[str] = UNSET
    prune: Optional[bool] = UNSET
    repository: Optional[str] = UNSET
    revision: Optional[str] = UNSET
    sync_options: Optional[list[str]] = Field(default=UNSET, alias="syncOptions")


class AkuityArgocdV1SyncOperationEventDetailsDict(TypedDict):
    dry_run: NotRequired[bool]
    initiated_by: NotRequired[AkuityArgocdV1OperationInitiatorDict]
    labels: NotRequired[dict[str, str]]
    project: NotRequired[str]
    prune: NotRequired[bool]
    repository: NotRequired[str]
    revision: NotRequired[str]
    sync_options: NotRequired[list[str]]
