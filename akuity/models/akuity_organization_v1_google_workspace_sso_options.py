from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1GoogleWorkspaceSsoOptions(SdkBaseModel):
    client_id: Optional[str] = Field(default=UNSET, alias="clientId")
    client_secret: Optional[str] = Field(default=UNSET, alias="clientSecret")
    domain_aliases: Optional[list[str]] = Field(default=UNSET, alias="domainAliases")
    google_workspace_domain: Optional[str] = Field(default=UNSET, alias="googleWorkspaceDomain")


class AkuityOrganizationV1GoogleWorkspaceSsoOptionsDict(TypedDict):
    client_id: NotRequired[str]
    client_secret: NotRequired[str]
    domain_aliases: NotRequired[list[str]]
    google_workspace_domain: NotRequired[str]
