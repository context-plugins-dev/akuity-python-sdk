from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1RepoSpec(SdkBaseModel):
    repo_url: Optional[str] = Field(default=UNSET, alias="repoUrl")
    revision: Optional[str] = UNSET


class AkuityArgocdV1RepoSpecDict(TypedDict):
    repo_url: NotRequired[str]
    revision: NotRequired[str]
