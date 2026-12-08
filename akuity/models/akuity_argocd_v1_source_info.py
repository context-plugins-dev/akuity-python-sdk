from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_manifest_source import AkuityArgocdV1ManifestSource, AkuityArgocdV1ManifestSourceDict


class AkuityArgocdV1SourceInfo(SdkBaseModel):
    cluster_overrides: Optional[dict[str, AkuityArgocdV1ManifestSource]] = Field(
        default=UNSET, alias="clusterOverrides"
    )
    default_manifest: Optional[AkuityArgocdV1ManifestSource] = Field(default=UNSET, alias="defaultManifest")
    env_overrides: Optional[dict[str, AkuityArgocdV1ManifestSource]] = Field(default=UNSET, alias="envOverrides")


class AkuityArgocdV1SourceInfoDict(TypedDict):
    cluster_overrides: NotRequired[dict[str, AkuityArgocdV1ManifestSourceDict]]
    default_manifest: NotRequired[AkuityArgocdV1ManifestSourceDict]
    env_overrides: NotRequired[dict[str, AkuityArgocdV1ManifestSourceDict]]
