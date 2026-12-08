from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_object_selector import AkuityArgocdV1ObjectSelector, AkuityArgocdV1ObjectSelectorDict


class AkuityArgocdV1ClusterSecretMapping(SdkBaseModel):
    clusters: Optional[AkuityArgocdV1ObjectSelector] = UNSET
    secrets: Optional[AkuityArgocdV1ObjectSelector] = UNSET


class AkuityArgocdV1ClusterSecretMappingDict(TypedDict):
    clusters: NotRequired[AkuityArgocdV1ObjectSelectorDict]
    secrets: NotRequired[AkuityArgocdV1ObjectSelectorDict]
