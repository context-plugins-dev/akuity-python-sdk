from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ClusterArgoCdNotificationsSettings(SdkBaseModel):
    in_cluster_settings: Optional[bool] = Field(default=UNSET, alias="inClusterSettings")


class AkuityArgocdV1ClusterArgoCdNotificationsSettingsDict(TypedDict):
    in_cluster_settings: NotRequired[bool]
