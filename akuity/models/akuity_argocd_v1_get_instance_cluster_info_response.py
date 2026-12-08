from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1GetInstanceClusterInfoResponse(SdkBaseModel):
    has_applications: Optional[bool] = Field(default=UNSET, alias="hasApplications")


class AkuityArgocdV1GetInstanceClusterInfoResponseDict(TypedDict):
    has_applications: NotRequired[bool]
