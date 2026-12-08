from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_applications_health import AkuityArgocdV1ApplicationsHealth, AkuityArgocdV1ApplicationsHealthDict
from .akuity_argocd_v1_applications_sync_status import (
    AkuityArgocdV1ApplicationsSyncStatus,
    AkuityArgocdV1ApplicationsSyncStatusDict,
)


class AkuityArgocdV1ApplicationsStatus(SdkBaseModel):
    app_of_app_count: Optional[int] = Field(default=UNSET, alias="appOfAppCount")
    application_count: Optional[int] = Field(default=UNSET, alias="applicationCount")
    error_count: Optional[int] = Field(default=UNSET, alias="errorCount")
    health: Optional[AkuityArgocdV1ApplicationsHealth] = UNSET
    resources_count: Optional[int] = Field(default=UNSET, alias="resourcesCount")
    sync_in_progress_count: Optional[int] = Field(default=UNSET, alias="syncInProgressCount")
    sync_status: Optional[AkuityArgocdV1ApplicationsSyncStatus] = Field(default=UNSET, alias="syncStatus")
    warning_count: Optional[int] = Field(default=UNSET, alias="warningCount")


class AkuityArgocdV1ApplicationsStatusDict(TypedDict):
    app_of_app_count: NotRequired[int]
    application_count: NotRequired[int]
    error_count: NotRequired[int]
    health: NotRequired[AkuityArgocdV1ApplicationsHealthDict]
    resources_count: NotRequired[int]
    sync_in_progress_count: NotRequired[int]
    sync_status: NotRequired[AkuityArgocdV1ApplicationsSyncStatusDict]
    warning_count: NotRequired[int]
