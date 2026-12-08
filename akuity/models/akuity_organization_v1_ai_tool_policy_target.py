from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.akuity_organization_v1_ai_tool_policy_action_type import AkuityOrganizationV1AiToolPolicyActionTypeOrStr


class AkuityOrganizationV1AiToolPolicyTarget(SdkBaseModel):
    action_args: Optional[str] = Field(default=UNSET, alias="actionArgs")
    action_name: Optional[str] = Field(default=UNSET, alias="actionName")
    action_type: Optional[AkuityOrganizationV1AiToolPolicyActionTypeOrStr] = Field(default=UNSET, alias="actionType")
    argocd_applications: Optional[list[str]] = Field(default=UNSET, alias="argocdApplications")
    clusters: Optional[list[str]] = UNSET
    k8s_namespaces: Optional[list[str]] = Field(default=UNSET, alias="k8sNamespaces")
    kargo_projects: Optional[list[str]] = Field(default=UNSET, alias="kargoProjects")
    runbooks: Optional[list[str]] = UNSET


class AkuityOrganizationV1AiToolPolicyTargetDict(TypedDict):
    action_args: NotRequired[str]
    action_name: NotRequired[str]
    action_type: NotRequired[AkuityOrganizationV1AiToolPolicyActionTypeOrStr]
    argocd_applications: NotRequired[list[str]]
    clusters: NotRequired[list[str]]
    k8s_namespaces: NotRequired[list[str]]
    kargo_projects: NotRequired[list[str]]
    runbooks: NotRequired[list[str]]
