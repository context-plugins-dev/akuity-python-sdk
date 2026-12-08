from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1GetInstanceImageUpdaterSettingsResponse(SdkBaseModel):
    config: Optional[dict[str, str]] = UNSET
    owned_by_cluster: Optional[str] = Field(default=UNSET, alias="ownedByCluster")
    secret: Optional[dict[str, str]] = UNSET
    ssh_config: Optional[dict[str, str]] = Field(default=UNSET, alias="sshConfig")
    version: Optional[str] = UNSET


class AkuityArgocdV1GetInstanceImageUpdaterSettingsResponseDict(TypedDict):
    config: NotRequired[dict[str, str]]
    owned_by_cluster: NotRequired[str]
    secret: NotRequired[dict[str, str]]
    ssh_config: NotRequired[dict[str, str]]
    version: NotRequired[str]
