from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ClusterCompatibility(SdkBaseModel):
    ipv6_only: Optional[bool] = Field(default=UNSET, alias="ipv6Only")


class AkuityArgocdV1ClusterCompatibilityDict(TypedDict):
    ipv6_only: NotRequired[bool]
