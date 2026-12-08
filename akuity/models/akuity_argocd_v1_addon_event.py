from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .akuity_argocd_v1_chart_dependency import AkuityArgocdV1ChartDependency, AkuityArgocdV1ChartDependencyDict


class AkuityArgocdV1AddonEvent(SdkBaseModel):
    dependencies: Optional[list[AkuityArgocdV1ChartDependency]] = UNSET
    message: Optional[str] = UNSET
    time: Optional[RFC3339DateTime] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")


class AkuityArgocdV1AddonEventDict(TypedDict):
    dependencies: NotRequired[list[AkuityArgocdV1ChartDependencyDict]]
    message: NotRequired[str]
    time: NotRequired[RFC3339DateTime]
    type_: NotRequired[str]
