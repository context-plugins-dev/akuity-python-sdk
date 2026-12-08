from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_addon_error import AkuityArgocdV1AddonError, AkuityArgocdV1AddonErrorDict


class AkuityArgocdV1AddonErrorList(SdkBaseModel):
    errors: Optional[list[AkuityArgocdV1AddonError]] = UNSET


class AkuityArgocdV1AddonErrorListDict(TypedDict):
    errors: NotRequired[list[AkuityArgocdV1AddonErrorDict]]
