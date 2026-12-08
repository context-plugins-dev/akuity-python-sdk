from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1WebhookNotificationFilter(SdkBaseModel):
    argocd_cluster_names: Optional[list[str]] = Field(default=UNSET, alias="argocdClusterNames")
    argocd_instance_names: Optional[list[str]] = Field(default=UNSET, alias="argocdInstanceNames")
    events: Optional[list[str]] = UNSET
    filter_argocd_cluster_names: Optional[bool] = Field(default=UNSET, alias="filterArgocdClusterNames")
    filter_argocd_instance_names: Optional[bool] = Field(default=UNSET, alias="filterArgocdInstanceNames")
    filter_kargo_agent_names: Optional[bool] = Field(default=UNSET, alias="filterKargoAgentNames")
    filter_kargo_instance_names: Optional[bool] = Field(default=UNSET, alias="filterKargoInstanceNames")
    kargo_agent_names: Optional[list[str]] = Field(default=UNSET, alias="kargoAgentNames")
    kargo_instance_names: Optional[list[str]] = Field(default=UNSET, alias="kargoInstanceNames")


class AkuityOrganizationV1WebhookNotificationFilterDict(TypedDict):
    argocd_cluster_names: NotRequired[list[str]]
    argocd_instance_names: NotRequired[list[str]]
    events: NotRequired[list[str]]
    filter_argocd_cluster_names: NotRequired[bool]
    filter_argocd_instance_names: NotRequired[bool]
    filter_kargo_agent_names: NotRequired[bool]
    filter_kargo_instance_names: NotRequired[bool]
    kargo_agent_names: NotRequired[list[str]]
    kargo_instance_names: NotRequired[list[str]]
