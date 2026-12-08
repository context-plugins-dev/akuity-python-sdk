from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1UpdateInstanceClustersResponse(SdkBaseModel):
    skipped_clusters: Optional[list[str]] = Field(default=UNSET, alias="skippedClusters")


class AkuityArgocdV1UpdateInstanceClustersResponseDict(TypedDict):
    skipped_clusters: NotRequired[list[str]]
