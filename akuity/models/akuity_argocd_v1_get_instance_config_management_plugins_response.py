from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_config_management_plugin import (
    AkuityArgocdV1ConfigManagementPlugin,
    AkuityArgocdV1ConfigManagementPluginDict,
)


class AkuityArgocdV1GetInstanceConfigManagementPluginsResponse(SdkBaseModel):
    plugins: Optional[list[AkuityArgocdV1ConfigManagementPlugin]] = UNSET


class AkuityArgocdV1GetInstanceConfigManagementPluginsResponseDict(TypedDict):
    plugins: NotRequired[list[AkuityArgocdV1ConfigManagementPluginDict]]
