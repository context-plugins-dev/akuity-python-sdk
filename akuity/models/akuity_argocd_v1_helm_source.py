from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_chart_dependency import AkuityArgocdV1ChartDependency, AkuityArgocdV1ChartDependencyDict


class AkuityArgocdV1HelmSource(SdkBaseModel):
    dependencies: Optional[list[AkuityArgocdV1ChartDependency]] = UNSET
    values: Optional[dict[str, str]] = UNSET


class AkuityArgocdV1HelmSourceDict(TypedDict):
    dependencies: NotRequired[list[AkuityArgocdV1ChartDependencyDict]]
    values: NotRequired[dict[str, str]]
