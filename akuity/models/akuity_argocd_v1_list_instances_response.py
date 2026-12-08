from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_instance import AkuityArgocdV1Instance, AkuityArgocdV1InstanceDict


class AkuityArgocdV1ListInstancesResponse(SdkBaseModel):
    instances: Optional[list[AkuityArgocdV1Instance]] = UNSET


class AkuityArgocdV1ListInstancesResponseDict(TypedDict):
    instances: NotRequired[list[AkuityArgocdV1InstanceDict]]
