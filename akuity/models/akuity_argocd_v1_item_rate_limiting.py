from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ItemRateLimiting(SdkBaseModel):
    backoff_factor: Optional[float] = Field(default=UNSET, alias="backoffFactor")
    base_delay: Optional[int] = Field(default=UNSET, alias="baseDelay")
    enabled: Optional[bool] = UNSET
    failure_cooldown: Optional[int] = Field(default=UNSET, alias="failureCooldown")
    max_delay: Optional[int] = Field(default=UNSET, alias="maxDelay")


class AkuityArgocdV1ItemRateLimitingDict(TypedDict):
    backoff_factor: NotRequired[float]
    base_delay: NotRequired[int]
    enabled: NotRequired[bool]
    failure_cooldown: NotRequired[int]
    max_delay: NotRequired[int]
