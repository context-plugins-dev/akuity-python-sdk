from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1CustomDeprecatedApi(SdkBaseModel):
    api_version: Optional[str] = Field(default=UNSET, alias="apiVersion")
    deprecated_in_kubernetes_version: Optional[str] = Field(default=UNSET, alias="deprecatedInKubernetesVersion")
    new_api_version: Optional[str] = Field(default=UNSET, alias="newApiVersion")
    unavailable_in_kubernetes_version: Optional[str] = Field(default=UNSET, alias="unavailableInKubernetesVersion")


class AkuityArgocdV1CustomDeprecatedApiDict(TypedDict):
    api_version: NotRequired[str]
    deprecated_in_kubernetes_version: NotRequired[str]
    new_api_version: NotRequired[str]
    unavailable_in_kubernetes_version: NotRequired[str]
