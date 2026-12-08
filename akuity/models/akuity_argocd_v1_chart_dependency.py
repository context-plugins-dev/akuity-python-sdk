from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ChartDependency(SdkBaseModel):
    name: Optional[str] = UNSET
    repository: Optional[str] = UNSET
    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    version: Optional[str] = UNSET


class AkuityArgocdV1ChartDependencyDict(TypedDict):
    name: NotRequired[str]
    repository: NotRequired[str]
    repository_name: NotRequired[str]
    version: NotRequired[str]
