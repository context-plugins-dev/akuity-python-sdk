from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1TargetSelector(SdkBaseModel):
    argocd_applications: Optional[list[str]] = Field(default=UNSET, alias="argocdApplications")
    clusters: Optional[list[str]] = UNSET
    degraded_for: Optional[str] = Field(default=UNSET, alias="degradedFor")
    k8s_namespaces: Optional[list[str]] = Field(default=UNSET, alias="k8sNamespaces")


class AkuityArgocdV1TargetSelectorDict(TypedDict):
    argocd_applications: NotRequired[list[str]]
    clusters: NotRequired[list[str]]
    degraded_for: NotRequired[str]
    k8s_namespaces: NotRequired[list[str]]
