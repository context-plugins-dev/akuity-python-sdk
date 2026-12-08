from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_helm_source import AkuityArgocdV1HelmSource, AkuityArgocdV1HelmSourceDict
from .akuity_argocd_v1_kustomize_source import AkuityArgocdV1KustomizeSource, AkuityArgocdV1KustomizeSourceDict


class AkuityArgocdV1ManifestSource(SdkBaseModel):
    helm_source: Optional[AkuityArgocdV1HelmSource] = Field(default=UNSET, alias="helmSource")
    kustomize_source: Optional[AkuityArgocdV1KustomizeSource] = Field(default=UNSET, alias="kustomizeSource")
    path: Optional[str] = UNSET


class AkuityArgocdV1ManifestSourceDict(TypedDict):
    helm_source: NotRequired[AkuityArgocdV1HelmSourceDict]
    kustomize_source: NotRequired[AkuityArgocdV1KustomizeSourceDict]
    path: NotRequired[str]
