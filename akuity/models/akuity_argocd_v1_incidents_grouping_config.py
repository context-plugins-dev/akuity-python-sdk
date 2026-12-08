from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1IncidentsGroupingConfig(SdkBaseModel):
    argocd_application_names: Optional[list[str]] = Field(default=UNSET, alias="argocdApplicationNames")
    k8s_namespaces: Optional[list[str]] = Field(default=UNSET, alias="k8sNamespaces")


class AkuityArgocdV1IncidentsGroupingConfigDict(TypedDict):
    argocd_application_names: NotRequired[list[str]]
    k8s_namespaces: NotRequired[list[str]]
