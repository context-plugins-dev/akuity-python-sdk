from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1Repository(SdkBaseModel):
    project: Optional[str] = UNSET
    repo: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")


class AkuityArgocdV1RepositoryDict(TypedDict):
    project: NotRequired[str]
    repo: NotRequired[str]
    type_: NotRequired[str]
