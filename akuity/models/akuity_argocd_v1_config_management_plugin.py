from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_plugin_spec import AkuityArgocdV1PluginSpec, AkuityArgocdV1PluginSpecDict


class AkuityArgocdV1ConfigManagementPlugin(SdkBaseModel):
    enabled: Optional[bool] = UNSET
    image: Optional[str] = UNSET
    name: Optional[str] = UNSET
    spec: Optional[AkuityArgocdV1PluginSpec] = UNSET


class AkuityArgocdV1ConfigManagementPluginDict(TypedDict):
    enabled: NotRequired[bool]
    image: NotRequired[str]
    name: NotRequired[str]
    spec: NotRequired[AkuityArgocdV1PluginSpecDict]
