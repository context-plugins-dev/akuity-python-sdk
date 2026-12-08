from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuitySystemV1ExtensionInfoExtensionVersion(SdkBaseModel):
    sha256_sum: Optional[str] = Field(default=UNSET, alias="sha256Sum")
    url: Optional[str] = UNSET
    version: Optional[str] = UNSET


class AkuitySystemV1ExtensionInfoExtensionVersionDict(TypedDict):
    sha256_sum: NotRequired[str]
    url: NotRequired[str]
    version: NotRequired[str]
