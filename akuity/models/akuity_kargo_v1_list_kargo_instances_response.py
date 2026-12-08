from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_kargo_instance import AkuityKargoV1KargoInstance, AkuityKargoV1KargoInstanceDict


class AkuityKargoV1ListKargoInstancesResponse(SdkBaseModel):
    instances: Optional[list[AkuityKargoV1KargoInstance]] = UNSET


class AkuityKargoV1ListKargoInstancesResponseDict(TypedDict):
    instances: NotRequired[list[AkuityKargoV1KargoInstanceDict]]
