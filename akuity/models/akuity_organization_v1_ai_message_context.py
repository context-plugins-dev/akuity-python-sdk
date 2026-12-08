from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_argo_cd_app_context import (
    AkuityOrganizationV1ArgoCdAppContext,
    AkuityOrganizationV1ArgoCdAppContextDict,
)
from .akuity_organization_v1_argo_cd_cluster_context import (
    AkuityOrganizationV1ArgoCdClusterContext,
    AkuityOrganizationV1ArgoCdClusterContextDict,
)
from .akuity_organization_v1_argo_cd_instance_context import (
    AkuityOrganizationV1ArgoCdInstanceContext,
    AkuityOrganizationV1ArgoCdInstanceContextDict,
)
from .akuity_organization_v1_k8_s_namespace_context import (
    AkuityOrganizationV1K8SNamespaceContext,
    AkuityOrganizationV1K8SNamespaceContextDict,
)
from .akuity_organization_v1_kargo_project_context import (
    AkuityOrganizationV1KargoProjectContext,
    AkuityOrganizationV1KargoProjectContextDict,
)


class AkuityOrganizationV1AiMessageContext(SdkBaseModel):
    argo_cd_app: Optional[AkuityOrganizationV1ArgoCdAppContext] = Field(default=UNSET, alias="argoCdApp")
    argo_cd_cluster: Optional[AkuityOrganizationV1ArgoCdClusterContext] = Field(default=UNSET, alias="argoCdCluster")
    argo_cd_instance: Optional[AkuityOrganizationV1ArgoCdInstanceContext] = Field(default=UNSET, alias="argoCdInstance")
    k8s_namespace: Optional[AkuityOrganizationV1K8SNamespaceContext] = Field(default=UNSET, alias="k8sNamespace")
    kargo_project: Optional[AkuityOrganizationV1KargoProjectContext] = Field(default=UNSET, alias="kargoProject")


class AkuityOrganizationV1AiMessageContextDict(TypedDict):
    argo_cd_app: NotRequired[AkuityOrganizationV1ArgoCdAppContextDict]
    argo_cd_cluster: NotRequired[AkuityOrganizationV1ArgoCdClusterContextDict]
    argo_cd_instance: NotRequired[AkuityOrganizationV1ArgoCdInstanceContextDict]
    k8s_namespace: NotRequired[AkuityOrganizationV1K8SNamespaceContextDict]
    kargo_project: NotRequired[AkuityOrganizationV1KargoProjectContextDict]
