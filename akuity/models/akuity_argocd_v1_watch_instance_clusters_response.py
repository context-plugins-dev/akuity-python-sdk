from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_cluster import AkuityArgocdV1Cluster, AkuityArgocdV1ClusterDict
from .enums.akuity_types_events_v1_event_type import AkuityTypesEventsV1EventTypeOrStr


class AkuityArgocdV1WatchInstanceClustersResponse(SdkBaseModel):
    item: Optional[AkuityArgocdV1Cluster] = UNSET
    type_: Optional[AkuityTypesEventsV1EventTypeOrStr] = Field(default=UNSET, alias="type")


class AkuityArgocdV1WatchInstanceClustersResponseDict(TypedDict):
    item: NotRequired[AkuityArgocdV1ClusterDict]
    type_: NotRequired[AkuityTypesEventsV1EventTypeOrStr]
