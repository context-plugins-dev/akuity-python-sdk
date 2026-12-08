from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_resources import AkuityArgocdV1Resources, AkuityArgocdV1ResourcesDict


class AkuityArgocdV1AppControllerAutoScalingConfig(SdkBaseModel):
    resource_maximum: Optional[AkuityArgocdV1Resources] = Field(default=UNSET, alias="resourceMaximum")
    resource_minimum: Optional[AkuityArgocdV1Resources] = Field(default=UNSET, alias="resourceMinimum")


class AkuityArgocdV1AppControllerAutoScalingConfigDict(TypedDict):
    resource_maximum: NotRequired[AkuityArgocdV1ResourcesDict]
    resource_minimum: NotRequired[AkuityArgocdV1ResourcesDict]
