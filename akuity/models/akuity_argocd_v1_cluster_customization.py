from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ClusterCustomization(SdkBaseModel):
    app_replication: Optional[bool] = Field(default=UNSET, alias="appReplication")
    auto_upgrade_disabled: Optional[bool] = Field(default=UNSET, alias="autoUpgradeDisabled")
    kustomization: Optional[dict[str, Any]] = UNSET
    redis_tunneling: Optional[bool] = Field(default=UNSET, alias="redisTunneling")
    server_side_diff_enabled: Optional[bool] = Field(default=UNSET, alias="serverSideDiffEnabled")


class AkuityArgocdV1ClusterCustomizationDict(TypedDict):
    app_replication: NotRequired[bool]
    auto_upgrade_disabled: NotRequired[bool]
    kustomization: NotRequired[dict[str, Any]]
    redis_tunneling: NotRequired[bool]
    server_side_diff_enabled: NotRequired[bool]
