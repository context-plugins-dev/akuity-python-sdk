from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_types_secrets_v1_cluster_secret_mapping import (
    AkuityTypesSecretsV1ClusterSecretMapping,
    AkuityTypesSecretsV1ClusterSecretMappingDict,
)


class AkuityTypesSecretsV1SecretsManagementConfig(SdkBaseModel):
    destinations: Optional[list[AkuityTypesSecretsV1ClusterSecretMapping]] = UNSET
    sources: Optional[list[AkuityTypesSecretsV1ClusterSecretMapping]] = UNSET


class AkuityTypesSecretsV1SecretsManagementConfigDict(TypedDict):
    destinations: NotRequired[list[AkuityTypesSecretsV1ClusterSecretMappingDict]]
    sources: NotRequired[list[AkuityTypesSecretsV1ClusterSecretMappingDict]]
