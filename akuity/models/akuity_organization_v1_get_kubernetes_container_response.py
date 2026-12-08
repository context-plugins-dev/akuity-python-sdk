from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_container import AkuityOrganizationV1Container, AkuityOrganizationV1ContainerDict


class AkuityOrganizationV1GetKubernetesContainerResponse(SdkBaseModel):
    container: Optional[AkuityOrganizationV1Container] = UNSET


class AkuityOrganizationV1GetKubernetesContainerResponseDict(TypedDict):
    container: NotRequired[AkuityOrganizationV1ContainerDict]
