from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1KubernetesResourceDiffItem(SdkBaseModel):
    group: Optional[str] = UNSET
    kind: Optional[str] = UNSET
    live_state: Optional[str] = Field(default=UNSET, alias="liveState")
    name: Optional[str] = UNSET
    namespace: Optional[str] = UNSET
    normalized_live_state: Optional[str] = Field(default=UNSET, alias="normalizedLiveState")
    predicted_live_state: Optional[str] = Field(default=UNSET, alias="predictedLiveState")
    resource_version: Optional[str] = Field(default=UNSET, alias="resourceVersion")
    target_state: Optional[str] = Field(default=UNSET, alias="targetState")


class AkuityOrganizationV1KubernetesResourceDiffItemDict(TypedDict):
    group: NotRequired[str]
    kind: NotRequired[str]
    live_state: NotRequired[str]
    name: NotRequired[str]
    namespace: NotRequired[str]
    normalized_live_state: NotRequired[str]
    predicted_live_state: NotRequired[str]
    resource_version: NotRequired[str]
    target_state: NotRequired[str]
