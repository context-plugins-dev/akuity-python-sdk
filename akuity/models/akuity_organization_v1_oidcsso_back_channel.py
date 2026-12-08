from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1OidcssoBackChannel(SdkBaseModel):
    authorization_endpoint: Optional[str] = Field(default=UNSET, alias="authorizationEndpoint")
    client_secret: Optional[str] = Field(default=UNSET, alias="clientSecret")
    issuer: Optional[str] = UNSET
    jwks_uri: Optional[str] = Field(default=UNSET, alias="jwksUri")
    token_endpoint: Optional[str] = Field(default=UNSET, alias="tokenEndpoint")


class AkuityOrganizationV1OidcssoBackChannelDict(TypedDict):
    authorization_endpoint: NotRequired[str]
    client_secret: NotRequired[str]
    issuer: NotRequired[str]
    jwks_uri: NotRequired[str]
    token_endpoint: NotRequired[str]
