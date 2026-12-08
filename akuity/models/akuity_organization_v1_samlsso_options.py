from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_samlsso_connection_details import (
    AkuityOrganizationV1SamlssoConnectionDetails,
    AkuityOrganizationV1SamlssoConnectionDetailsDict,
)


class AkuityOrganizationV1SamlssoOptions(SdkBaseModel):
    connection_details: Optional[AkuityOrganizationV1SamlssoConnectionDetails] = Field(
        default=UNSET, alias="connectionDetails"
    )
    domain: Optional[str] = UNSET
    domain_aliases: Optional[list[str]] = Field(default=UNSET, alias="domainAliases")
    metadata_xml: Optional[str] = Field(default=UNSET, alias="metadataXml")


class AkuityOrganizationV1SamlssoOptionsDict(TypedDict):
    connection_details: NotRequired[AkuityOrganizationV1SamlssoConnectionDetailsDict]
    domain: NotRequired[str]
    domain_aliases: NotRequired[list[str]]
    metadata_xml: NotRequired[str]
