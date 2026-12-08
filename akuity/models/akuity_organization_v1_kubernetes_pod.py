from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1KubernetesPod(SdkBaseModel):
    cluster_name: Optional[str] = Field(default=UNSET, alias="clusterName")
    fill_value: Optional[float] = Field(default=UNSET, alias="fillValue")
    groups: Optional[list[str]] = UNSET
    id: Optional[str] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    instance_name: Optional[str] = Field(default=UNSET, alias="instanceName")
    name: Optional[str] = UNSET
    namespace: Optional[str] = UNSET


class AkuityOrganizationV1KubernetesPodDict(TypedDict):
    cluster_name: NotRequired[str]
    fill_value: NotRequired[float]
    groups: NotRequired[list[str]]
    id: NotRequired[str]
    instance_id: NotRequired[str]
    instance_name: NotRequired[str]
    name: NotRequired[str]
    namespace: NotRequired[str]
