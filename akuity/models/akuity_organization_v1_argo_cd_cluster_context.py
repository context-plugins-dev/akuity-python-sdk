from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1ArgoCdClusterContext(SdkBaseModel):
    cluster_id: Optional[str] = Field(default=UNSET, alias="clusterId")
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")


class AkuityOrganizationV1ArgoCdClusterContextDict(TypedDict):
    cluster_id: NotRequired[str]
    instance_id: NotRequired[str]
