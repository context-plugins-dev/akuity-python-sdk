from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1TimelineResource(SdkBaseModel):
    cluster_id: Optional[str] = Field(default=UNSET, alias="clusterId")
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    timeline_resource_id: Optional[str] = Field(default=UNSET, alias="timelineResourceId")


class AkuityOrganizationV1TimelineResourceDict(TypedDict):
    cluster_id: NotRequired[str]
    instance_id: NotRequired[str]
    timeline_resource_id: NotRequired[str]
