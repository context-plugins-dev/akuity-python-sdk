from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuitySystemV1EventFilters(SdkBaseModel):
    supported_filters: Optional[list[str]] = Field(default=UNSET, alias="supportedFilters")


class AkuitySystemV1EventFiltersDict(TypedDict):
    supported_filters: NotRequired[list[str]]
