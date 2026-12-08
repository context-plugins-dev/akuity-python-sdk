from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ClusterAddonsExtension(SdkBaseModel):
    allowed_groups: Optional[list[str]] = Field(default=UNSET, alias="allowedGroups")
    allowed_usernames: Optional[list[str]] = Field(default=UNSET, alias="allowedUsernames")
    enabled: Optional[bool] = UNSET


class AkuityArgocdV1ClusterAddonsExtensionDict(TypedDict):
    allowed_groups: NotRequired[list[str]]
    allowed_usernames: NotRequired[list[str]]
    enabled: NotRequired[bool]
