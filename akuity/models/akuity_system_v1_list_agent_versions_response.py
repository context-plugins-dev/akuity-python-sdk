from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuitySystemV1ListAgentVersionsResponse(SdkBaseModel):
    agent_versions: Optional[list[str]] = Field(default=UNSET, alias="agentVersions")


class AkuitySystemV1ListAgentVersionsResponseDict(TypedDict):
    agent_versions: NotRequired[list[str]]
