from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_resources import AkuityArgocdV1Resources, AkuityArgocdV1ResourcesDict


class AkuityArgocdV1RepoServerResources(SdkBaseModel):
    limits: Optional[AkuityArgocdV1Resources] = UNSET
    replicas: Optional[int] = UNSET
    requests: Optional[AkuityArgocdV1Resources] = UNSET


class AkuityArgocdV1RepoServerResourcesDict(TypedDict):
    limits: NotRequired[AkuityArgocdV1ResourcesDict]
    replicas: NotRequired[int]
    requests: NotRequired[AkuityArgocdV1ResourcesDict]
