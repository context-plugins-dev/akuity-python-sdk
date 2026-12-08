from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_system_v1_component_version import AkuitySystemV1ComponentVersion, AkuitySystemV1ComponentVersionDict


class AkuitySystemV1ListKargoVersionsResponse(SdkBaseModel):
    kargo_versions: Optional[list[AkuitySystemV1ComponentVersion]] = Field(default=UNSET, alias="kargoVersions")


class AkuitySystemV1ListKargoVersionsResponseDict(TypedDict):
    kargo_versions: NotRequired[list[AkuitySystemV1ComponentVersionDict]]
