from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1AppDeletionOptions(SdkBaseModel):
    non_cascade: Optional[bool] = Field(default=UNSET, alias="nonCascade")


class AkuityArgocdV1AppDeletionOptionsDict(TypedDict):
    non_cascade: NotRequired[bool]
