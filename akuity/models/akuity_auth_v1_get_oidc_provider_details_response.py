from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityAuthV1GetOidcProviderDetailsResponse(SdkBaseModel):
    authorization_endpoint: Optional[str] = Field(default=UNSET, alias="authorizationEndpoint")
    issuer: Optional[str] = UNSET
    jwks_uri: Optional[str] = Field(default=UNSET, alias="jwksUri")
    token_endpoint: Optional[str] = Field(default=UNSET, alias="tokenEndpoint")
    userinfo_endpoint: Optional[str] = Field(default=UNSET, alias="userinfoEndpoint")


class AkuityAuthV1GetOidcProviderDetailsResponseDict(TypedDict):
    authorization_endpoint: NotRequired[str]
    issuer: NotRequired[str]
    jwks_uri: NotRequired[str]
    token_endpoint: NotRequired[str]
    userinfo_endpoint: NotRequired[str]
