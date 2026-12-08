from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1IncidentWebhookConfig(SdkBaseModel):
    argocd_application_name_path: Optional[str] = Field(default=UNSET, alias="argocdApplicationNamePath")
    argocd_application_namespace_path: Optional[str] = Field(default=UNSET, alias="argocdApplicationNamespacePath")
    cluster_path: Optional[str] = Field(default=UNSET, alias="clusterPath")
    description_path: Optional[str] = Field(default=UNSET, alias="descriptionPath")
    k8s_namespace_path: Optional[str] = Field(default=UNSET, alias="k8sNamespacePath")
    name: Optional[str] = UNSET


class AkuityArgocdV1IncidentWebhookConfigDict(TypedDict):
    argocd_application_name_path: NotRequired[str]
    argocd_application_namespace_path: NotRequired[str]
    cluster_path: NotRequired[str]
    description_path: NotRequired[str]
    k8s_namespace_path: NotRequired[str]
    name: NotRequired[str]
