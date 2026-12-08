from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ManagedClusterConfig(SdkBaseModel):
    secret_key: Optional[str] = Field(default=UNSET, alias="secretKey")
    secret_name: Optional[str] = Field(default=UNSET, alias="secretName")


class AkuityArgocdV1ManagedClusterConfigDict(TypedDict):
    secret_key: NotRequired[str]
    secret_name: NotRequired[str]
