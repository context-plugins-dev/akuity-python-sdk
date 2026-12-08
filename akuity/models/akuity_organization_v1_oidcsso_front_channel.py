from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1OidcssoFrontChannel(SdkBaseModel):
    authorization_endpoint: Optional[str] = Field(default=UNSET, alias="authorizationEndpoint")
    issuer: Optional[str] = UNSET
    jwks_uri: Optional[str] = Field(default=UNSET, alias="jwksUri")


class AkuityOrganizationV1OidcssoFrontChannelDict(TypedDict):
    authorization_endpoint: NotRequired[str]
    issuer: NotRequired[str]
    jwks_uri: NotRequired[str]
