from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_kargo_instance import AkuityKargoV1KargoInstance, AkuityKargoV1KargoInstanceDict


class AkuityKargoV1UpdateKargoInstanceWorkspaceResponse(SdkBaseModel):
    instance: Optional[AkuityKargoV1KargoInstance] = UNSET


class AkuityKargoV1UpdateKargoInstanceWorkspaceResponseDict(TypedDict):
    instance: NotRequired[AkuityKargoV1KargoInstanceDict]
