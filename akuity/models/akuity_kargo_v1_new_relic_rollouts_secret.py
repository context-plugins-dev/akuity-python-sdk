from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityKargoV1NewRelicRolloutsSecret(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    base_url_nerdgraph: Optional[str] = Field(default=UNSET, alias="baseUrlNerdgraph")
    base_url_rest: Optional[str] = Field(default=UNSET, alias="baseUrlRest")
    personal_api_key: Optional[str] = Field(default=UNSET, alias="personalApiKey")
    region: Optional[str] = UNSET


class AkuityKargoV1NewRelicRolloutsSecretDict(TypedDict):
    account_id: NotRequired[str]
    base_url_nerdgraph: NotRequired[str]
    base_url_rest: NotRequired[str]
    personal_api_key: NotRequired[str]
    region: NotRequired[str]
