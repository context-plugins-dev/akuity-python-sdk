from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_system_v1_component_version import AkuitySystemV1ComponentVersion, AkuitySystemV1ComponentVersionDict


class AkuitySystemV1ListArgoCdVersionsResponse(SdkBaseModel):
    argocd_versions: Optional[list[AkuitySystemV1ComponentVersion]] = Field(default=UNSET, alias="argocdVersions")


class AkuitySystemV1ListArgoCdVersionsResponseDict(TypedDict):
    argocd_versions: NotRequired[list[AkuitySystemV1ComponentVersionDict]]
