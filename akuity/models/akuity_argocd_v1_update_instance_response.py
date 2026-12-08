from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_instance import AkuityArgocdV1Instance, AkuityArgocdV1InstanceDict


class AkuityArgocdV1UpdateInstanceResponse(SdkBaseModel):
    instance: Optional[AkuityArgocdV1Instance] = UNSET


class AkuityArgocdV1UpdateInstanceResponseDict(TypedDict):
    instance: NotRequired[AkuityArgocdV1InstanceDict]
