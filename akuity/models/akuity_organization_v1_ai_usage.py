from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1AiUsage(SdkBaseModel):
    cost: Optional[float] = UNSET
    tokens: Optional[int] = UNSET


class AkuityOrganizationV1AiUsageDict(TypedDict):
    cost: NotRequired[float]
    tokens: NotRequired[int]
