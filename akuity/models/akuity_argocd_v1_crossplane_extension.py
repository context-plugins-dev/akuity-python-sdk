from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_crossplane_extension_resource import (
    AkuityArgocdV1CrossplaneExtensionResource,
    AkuityArgocdV1CrossplaneExtensionResourceDict,
)


class AkuityArgocdV1CrossplaneExtension(SdkBaseModel):
    resources: Optional[list[AkuityArgocdV1CrossplaneExtensionResource]] = UNSET


class AkuityArgocdV1CrossplaneExtensionDict(TypedDict):
    resources: NotRequired[list[AkuityArgocdV1CrossplaneExtensionResourceDict]]
