from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1AzureAdssoOptions(SdkBaseModel):
    azure_ad_domain: Optional[str] = Field(default=UNSET, alias="azureAdDomain")
    client_id: Optional[str] = Field(default=UNSET, alias="clientId")
    client_secret: Optional[str] = Field(default=UNSET, alias="clientSecret")
    domain_alias: Optional[str] = Field(default=UNSET, alias="domainAlias")
    domain_aliases: Optional[list[str]] = Field(default=UNSET, alias="domainAliases")


class AkuityOrganizationV1AzureAdssoOptionsDict(TypedDict):
    azure_ad_domain: NotRequired[str]
    client_id: NotRequired[str]
    client_secret: NotRequired[str]
    domain_alias: NotRequired[str]
    domain_aliases: NotRequired[list[str]]
