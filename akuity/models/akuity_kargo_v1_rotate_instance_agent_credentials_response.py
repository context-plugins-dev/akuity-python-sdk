from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityKargoV1RotateInstanceAgentCredentialsResponse(SdkBaseModel):
    skipped_agents: Optional[list[str]] = Field(default=UNSET, alias="skippedAgents")


class AkuityKargoV1RotateInstanceAgentCredentialsResponseDict(TypedDict):
    skipped_agents: NotRequired[list[str]]
