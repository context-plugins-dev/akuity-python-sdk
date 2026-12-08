from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_resources import AkuityArgocdV1Resources, AkuityArgocdV1ResourcesDict


class AkuityArgocdV1RepoServerAutoScalingConfig(SdkBaseModel):
    replica_maximum: Optional[int] = Field(default=UNSET, alias="replicaMaximum")
    replica_minimum: Optional[int] = Field(default=UNSET, alias="replicaMinimum")
    resource_maximum: Optional[AkuityArgocdV1Resources] = Field(default=UNSET, alias="resourceMaximum")
    resource_minimum: Optional[AkuityArgocdV1Resources] = Field(default=UNSET, alias="resourceMinimum")


class AkuityArgocdV1RepoServerAutoScalingConfigDict(TypedDict):
    replica_maximum: NotRequired[int]
    replica_minimum: NotRequired[int]
    resource_maximum: NotRequired[AkuityArgocdV1ResourcesDict]
    resource_minimum: NotRequired[AkuityArgocdV1ResourcesDict]
