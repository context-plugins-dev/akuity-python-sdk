from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_instance_version import AkuityArgocdV1InstanceVersion, AkuityArgocdV1InstanceVersionDict


class AkuityArgocdV1ListInstanceVersionsResponse(SdkBaseModel):
    versions: Optional[list[AkuityArgocdV1InstanceVersion]] = UNSET


class AkuityArgocdV1ListInstanceVersionsResponseDict(TypedDict):
    versions: NotRequired[list[AkuityArgocdV1InstanceVersionDict]]
