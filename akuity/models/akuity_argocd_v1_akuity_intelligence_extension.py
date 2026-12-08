from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1AkuityIntelligenceExtension(SdkBaseModel):
    ai_support_engineer_enabled: Optional[bool] = Field(default=UNSET, alias="aiSupportEngineerEnabled")
    allowed_groups: Optional[list[str]] = Field(default=UNSET, alias="allowedGroups")
    allowed_usernames: Optional[list[str]] = Field(default=UNSET, alias="allowedUsernames")
    enabled: Optional[bool] = UNSET
    model_version: Optional[str] = Field(default=UNSET, alias="modelVersion")


class AkuityArgocdV1AkuityIntelligenceExtensionDict(TypedDict):
    ai_support_engineer_enabled: NotRequired[bool]
    allowed_groups: NotRequired[list[str]]
    allowed_usernames: NotRequired[list[str]]
    enabled: NotRequired[bool]
    model_version: NotRequired[str]
