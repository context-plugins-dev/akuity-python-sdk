from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityKargoV1DataDogRolloutsSecret(SdkBaseModel):
    address: Optional[str] = UNSET
    api_key: Optional[str] = Field(default=UNSET, alias="apiKey")
    app_key: Optional[str] = Field(default=UNSET, alias="appKey")


class AkuityKargoV1DataDogRolloutsSecretDict(TypedDict):
    address: NotRequired[str]
    api_key: NotRequired[str]
    app_key: NotRequired[str]
