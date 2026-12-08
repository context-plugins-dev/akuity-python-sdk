from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1KustomizeOptions(SdkBaseModel):
    name_prefix_template: Optional[str] = Field(default=UNSET, alias="namePrefixTemplate")
    name_suffix_template: Optional[str] = Field(default=UNSET, alias="nameSuffixTemplate")


class AkuityArgocdV1KustomizeOptionsDict(TypedDict):
    name_prefix_template: NotRequired[str]
    name_suffix_template: NotRequired[str]
