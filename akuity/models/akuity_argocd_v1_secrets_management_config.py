from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_cluster_secret_mapping import (
    AkuityArgocdV1ClusterSecretMapping,
    AkuityArgocdV1ClusterSecretMappingDict,
)


class AkuityArgocdV1SecretsManagementConfig(SdkBaseModel):
    destinations: Optional[list[AkuityArgocdV1ClusterSecretMapping]] = UNSET
    sources: Optional[list[AkuityArgocdV1ClusterSecretMapping]] = UNSET


class AkuityArgocdV1SecretsManagementConfigDict(TypedDict):
    destinations: NotRequired[list[AkuityArgocdV1ClusterSecretMappingDict]]
    sources: NotRequired[list[AkuityArgocdV1ClusterSecretMappingDict]]
