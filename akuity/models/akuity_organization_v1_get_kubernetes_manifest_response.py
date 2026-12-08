from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_cluster_resource import (
    AkuityOrganizationV1ClusterResource,
    AkuityOrganizationV1ClusterResourceDict,
)


class AkuityOrganizationV1GetKubernetesManifestResponse(SdkBaseModel):
    object_: Optional[dict[str, Any]] = Field(default=UNSET, alias="object")
    resource: Optional[AkuityOrganizationV1ClusterResource] = UNSET


class AkuityOrganizationV1GetKubernetesManifestResponseDict(TypedDict):
    object_: NotRequired[dict[str, Any]]
    resource: NotRequired[AkuityOrganizationV1ClusterResourceDict]
