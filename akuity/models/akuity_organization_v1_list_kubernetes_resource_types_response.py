from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_types_k8_sv1_resource_type import AkuityTypesK8SV1ResourceType, AkuityTypesK8SV1ResourceTypeDict


class AkuityOrganizationV1ListKubernetesResourceTypesResponse(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    resource_types: Optional[list[AkuityTypesK8SV1ResourceType]] = Field(default=UNSET, alias="resourceTypes")


class AkuityOrganizationV1ListKubernetesResourceTypesResponseDict(TypedDict):
    instance_id: NotRequired[str]
    resource_types: NotRequired[list[AkuityTypesK8SV1ResourceTypeDict]]
