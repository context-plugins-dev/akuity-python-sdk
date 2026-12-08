from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityKargoV1KargoApiSecret(SdkBaseModel):
    admin_account_password_hash: Optional[str] = Field(default=UNSET, alias="adminAccountPasswordHash")


class AkuityKargoV1KargoApiSecretDict(TypedDict):
    admin_account_password_hash: NotRequired[str]
