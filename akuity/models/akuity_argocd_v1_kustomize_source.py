from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_kustomize_helm_chart import (
    AkuityArgocdV1KustomizeHelmChart,
    AkuityArgocdV1KustomizeHelmChartDict,
)
from .akuity_argocd_v1_kustomize_image import AkuityArgocdV1KustomizeImage, AkuityArgocdV1KustomizeImageDict


class AkuityArgocdV1KustomizeSource(SdkBaseModel):
    helm_charts: Optional[list[AkuityArgocdV1KustomizeHelmChart]] = Field(default=UNSET, alias="helmCharts")
    images: Optional[list[AkuityArgocdV1KustomizeImage]] = UNSET


class AkuityArgocdV1KustomizeSourceDict(TypedDict):
    helm_charts: NotRequired[list[AkuityArgocdV1KustomizeHelmChartDict]]
    images: NotRequired[list[AkuityArgocdV1KustomizeImageDict]]
