from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_kubernetes_node import (
    AkuityOrganizationV1KubernetesNode,
    AkuityOrganizationV1KubernetesNodeDict,
)


class AkuityOrganizationV1GetKubernetesNodeResponse(SdkBaseModel):
    node: Optional[AkuityOrganizationV1KubernetesNode] = UNSET


class AkuityOrganizationV1GetKubernetesNodeResponseDict(TypedDict):
    node: NotRequired[AkuityOrganizationV1KubernetesNodeDict]
