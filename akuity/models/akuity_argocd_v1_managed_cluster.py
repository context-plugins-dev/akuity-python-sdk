from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ManagedCluster(SdkBaseModel):
    cluster_name: Optional[str] = Field(default=UNSET, alias="clusterName")


class AkuityArgocdV1ManagedClusterDict(TypedDict):
    cluster_name: NotRequired[str]
