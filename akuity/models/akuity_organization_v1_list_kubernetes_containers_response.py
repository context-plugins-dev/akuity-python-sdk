from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_container import AkuityOrganizationV1Container, AkuityOrganizationV1ContainerDict


class AkuityOrganizationV1ListKubernetesContainersResponse(SdkBaseModel):
    containers: Optional[list[AkuityOrganizationV1Container]] = UNSET
    count: Optional[int] = UNSET


class AkuityOrganizationV1ListKubernetesContainersResponseDict(TypedDict):
    containers: NotRequired[list[AkuityOrganizationV1ContainerDict]]
    count: NotRequired[int]
