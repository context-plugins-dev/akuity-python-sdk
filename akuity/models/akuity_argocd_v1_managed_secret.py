from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_object_selector import AkuityArgocdV1ObjectSelector, AkuityArgocdV1ObjectSelectorDict
from .enums.akuity_argocd_v1_managed_secret_type import AkuityArgocdV1ManagedSecretTypeOrStr


class AkuityArgocdV1ManagedSecret(SdkBaseModel):
    allowed_clusters: Optional[list[str]] = Field(default=UNSET, alias="allowedClusters")
    cluster_selector: Optional[AkuityArgocdV1ObjectSelector] = Field(default=UNSET, alias="clusterSelector")
    labels: Optional[dict[str, str]] = UNSET
    name: Optional[str] = UNSET
    secret_keys: Optional[list[str]] = Field(default=UNSET, alias="secretKeys")
    type_: Optional[AkuityArgocdV1ManagedSecretTypeOrStr] = Field(default=UNSET, alias="type")


class AkuityArgocdV1ManagedSecretDict(TypedDict):
    allowed_clusters: NotRequired[list[str]]
    cluster_selector: NotRequired[AkuityArgocdV1ObjectSelectorDict]
    labels: NotRequired[dict[str, str]]
    name: NotRequired[str]
    secret_keys: NotRequired[list[str]]
    type_: NotRequired[AkuityArgocdV1ManagedSecretTypeOrStr]
