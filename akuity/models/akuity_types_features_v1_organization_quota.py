from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityTypesFeaturesV1OrganizationQuota(SdkBaseModel):
    audit_record_archive_months: Optional[str] = Field(default=UNSET, alias="auditRecordArchiveMonths")
    audit_record_months: Optional[str] = Field(default=UNSET, alias="auditRecordMonths")
    max_ai_cost_per_month: Optional[float] = Field(default=UNSET, alias="maxAiCostPerMonth")
    max_ai_tokens_per_month: Optional[str] = Field(default=UNSET, alias="maxAiTokensPerMonth")
    max_applications: Optional[str] = Field(default=UNSET, alias="maxApplications")
    max_clusters: Optional[str] = Field(default=UNSET, alias="maxClusters")
    max_instances: Optional[str] = Field(default=UNSET, alias="maxInstances")
    max_kargo_agents: Optional[str] = Field(default=UNSET, alias="maxKargoAgents")
    max_kargo_instances: Optional[str] = Field(default=UNSET, alias="maxKargoInstances")
    max_kargo_projects: Optional[str] = Field(default=UNSET, alias="maxKargoProjects")
    max_kargo_stages: Optional[str] = Field(default=UNSET, alias="maxKargoStages")
    max_org_members: Optional[str] = Field(default=UNSET, alias="maxOrgMembers")
    max_workspaces: Optional[str] = Field(default=UNSET, alias="maxWorkspaces")


class AkuityTypesFeaturesV1OrganizationQuotaDict(TypedDict):
    audit_record_archive_months: NotRequired[str]
    audit_record_months: NotRequired[str]
    max_ai_cost_per_month: NotRequired[float]
    max_ai_tokens_per_month: NotRequired[str]
    max_applications: NotRequired[str]
    max_clusters: NotRequired[str]
    max_instances: NotRequired[str]
    max_kargo_agents: NotRequired[str]
    max_kargo_instances: NotRequired[str]
    max_kargo_projects: NotRequired[str]
    max_kargo_stages: NotRequired[str]
    max_org_members: NotRequired[str]
    max_workspaces: NotRequired[str]
