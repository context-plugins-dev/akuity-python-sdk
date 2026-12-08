from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_types_secrets_v1_object_selector import (
    AkuityTypesSecretsV1ObjectSelector,
    AkuityTypesSecretsV1ObjectSelectorDict,
)


class AkuityTypesSecretsV1ClusterSecretMapping(SdkBaseModel):
    clusters: Optional[AkuityTypesSecretsV1ObjectSelector] = UNSET
    secrets: Optional[AkuityTypesSecretsV1ObjectSelector] = UNSET


class AkuityTypesSecretsV1ClusterSecretMappingDict(TypedDict):
    clusters: NotRequired[AkuityTypesSecretsV1ObjectSelectorDict]
    secrets: NotRequired[AkuityTypesSecretsV1ObjectSelectorDict]
