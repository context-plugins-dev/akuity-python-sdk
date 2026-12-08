from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1EnabledCluster(SdkBaseModel):
    cluster_id: Optional[str] = Field(default=UNSET, alias="clusterId")
    cluster_name: Optional[str] = Field(default=UNSET, alias="clusterName")
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    instance_name: Optional[str] = Field(default=UNSET, alias="instanceName")
    is_degraded: Optional[bool] = Field(default=UNSET, alias="isDegraded")
    is_direct_cluster: Optional[bool] = Field(default=UNSET, alias="isDirectCluster")
    is_enabled: Optional[bool] = Field(default=UNSET, alias="isEnabled")
    labels: Optional[dict[str, str]] = UNSET
    last_connect_time: Optional[str] = Field(default=UNSET, alias="lastConnectTime")
    last_refresh_time: Optional[str] = Field(default=UNSET, alias="lastRefreshTime")
    metric_server_unavailable: Optional[bool] = Field(default=UNSET, alias="metricServerUnavailable")
    shard: Optional[str] = UNSET


class AkuityOrganizationV1EnabledClusterDict(TypedDict):
    cluster_id: NotRequired[str]
    cluster_name: NotRequired[str]
    instance_id: NotRequired[str]
    instance_name: NotRequired[str]
    is_degraded: NotRequired[bool]
    is_direct_cluster: NotRequired[bool]
    is_enabled: NotRequired[bool]
    labels: NotRequired[dict[str, str]]
    last_connect_time: NotRequired[str]
    last_refresh_time: NotRequired[str]
    metric_server_unavailable: NotRequired[bool]
    shard: NotRequired[str]
