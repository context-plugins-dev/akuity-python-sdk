from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_resources import AkuityArgocdV1Resources, AkuityArgocdV1ResourcesDict


class AkuityArgocdV1ApplicationControllerResources(SdkBaseModel):
    limits: Optional[AkuityArgocdV1Resources] = UNSET
    requests: Optional[AkuityArgocdV1Resources] = UNSET


class AkuityArgocdV1ApplicationControllerResourcesDict(TypedDict):
    limits: NotRequired[AkuityArgocdV1ResourcesDict]
    requests: NotRequired[AkuityArgocdV1ResourcesDict]
