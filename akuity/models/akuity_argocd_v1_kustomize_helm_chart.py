from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1KustomizeHelmChart(SdkBaseModel):
    name: Optional[str] = UNSET
    version: Optional[str] = UNSET


class AkuityArgocdV1KustomizeHelmChartDict(TypedDict):
    name: NotRequired[str]
    version: NotRequired[str]
