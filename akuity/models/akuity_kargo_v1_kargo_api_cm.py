from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityKargoV1KargoApiCm(SdkBaseModel):
    admin_account_enabled: Optional[bool] = Field(default=UNSET, alias="adminAccountEnabled")
    admin_account_token_ttl: Optional[str] = Field(default=UNSET, alias="adminAccountTokenTtl")


class AkuityKargoV1KargoApiCmDict(TypedDict):
    admin_account_enabled: NotRequired[bool]
    admin_account_token_ttl: NotRequired[str]
