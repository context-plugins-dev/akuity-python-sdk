from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ClusterKubernetesStatus(SdkBaseModel):
    api_resource_count: Optional[int] = Field(default=UNSET, alias="apiResourceCount")
    kubernetes_version: Optional[str] = Field(default=UNSET, alias="kubernetesVersion")
    object_count: Optional[int] = Field(default=UNSET, alias="objectCount")


class AkuityArgocdV1ClusterKubernetesStatusDict(TypedDict):
    api_resource_count: NotRequired[int]
    kubernetes_version: NotRequired[str]
    object_count: NotRequired[int]
