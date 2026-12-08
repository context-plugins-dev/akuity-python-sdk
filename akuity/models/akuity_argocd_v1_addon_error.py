from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1AddonError(SdkBaseModel):
    error: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")


class AkuityArgocdV1AddonErrorDict(TypedDict):
    error: NotRequired[str]
    type_: NotRequired[str]
