from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityTypesFeaturesV1OrganizationUsage(SdkBaseModel):
    current_ai_cost_per_month: Optional[float] = Field(default=UNSET, alias="currentAiCostPerMonth")
    current_ai_tokens_per_month: Optional[str] = Field(default=UNSET, alias="currentAiTokensPerMonth")
    current_applications: Optional[str] = Field(default=UNSET, alias="currentApplications")
    current_clusters: Optional[str] = Field(default=UNSET, alias="currentClusters")
    current_instances: Optional[str] = Field(default=UNSET, alias="currentInstances")
    current_kargo_agents: Optional[str] = Field(default=UNSET, alias="currentKargoAgents")
    current_kargo_instances: Optional[str] = Field(default=UNSET, alias="currentKargoInstances")
    current_kargo_projects: Optional[str] = Field(default=UNSET, alias="currentKargoProjects")
    current_kargo_stages: Optional[str] = Field(default=UNSET, alias="currentKargoStages")
    current_org_members: Optional[str] = Field(default=UNSET, alias="currentOrgMembers")
    current_workspaces: Optional[str] = Field(default=UNSET, alias="currentWorkspaces")


class AkuityTypesFeaturesV1OrganizationUsageDict(TypedDict):
    current_ai_cost_per_month: NotRequired[float]
    current_ai_tokens_per_month: NotRequired[str]
    current_applications: NotRequired[str]
    current_clusters: NotRequired[str]
    current_instances: NotRequired[str]
    current_kargo_agents: NotRequired[str]
    current_kargo_instances: NotRequired[str]
    current_kargo_projects: NotRequired[str]
    current_kargo_stages: NotRequired[str]
    current_org_members: NotRequired[str]
    current_workspaces: NotRequired[str]
