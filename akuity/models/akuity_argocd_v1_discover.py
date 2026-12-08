from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_find import AkuityArgocdV1Find, AkuityArgocdV1FindDict


class AkuityArgocdV1Discover(SdkBaseModel):
    file_name: Optional[str] = Field(default=UNSET, alias="fileName")
    find: Optional[AkuityArgocdV1Find] = UNSET


class AkuityArgocdV1DiscoverDict(TypedDict):
    file_name: NotRequired[str]
    find: NotRequired[AkuityArgocdV1FindDict]
