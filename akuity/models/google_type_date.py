from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GoogleTypeDate(SdkBaseModel):
    day: Optional[int] = UNSET
    month: Optional[int] = UNSET
    year: Optional[int] = UNSET


class GoogleTypeDateDict(TypedDict):
    day: NotRequired[int]
    month: NotRequired[int]
    year: NotRequired[int]
