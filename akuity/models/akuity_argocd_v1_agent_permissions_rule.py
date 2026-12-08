from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1AgentPermissionsRule(SdkBaseModel):
    api_groups: Optional[list[str]] = Field(default=UNSET, alias="apiGroups")
    resources: Optional[list[str]] = UNSET
    verbs: Optional[list[str]] = UNSET


class AkuityArgocdV1AgentPermissionsRuleDict(TypedDict):
    api_groups: NotRequired[list[str]]
    resources: NotRequired[list[str]]
    verbs: NotRequired[list[str]]
