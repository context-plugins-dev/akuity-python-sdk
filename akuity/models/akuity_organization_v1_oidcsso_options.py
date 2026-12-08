from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_oidcsso_back_channel import (
    AkuityOrganizationV1OidcssoBackChannel,
    AkuityOrganizationV1OidcssoBackChannelDict,
)
from .akuity_organization_v1_oidcsso_front_channel import (
    AkuityOrganizationV1OidcssoFrontChannel,
    AkuityOrganizationV1OidcssoFrontChannelDict,
)


class AkuityOrganizationV1OidcssoOptions(SdkBaseModel):
    back: Optional[AkuityOrganizationV1OidcssoBackChannel] = UNSET
    client_id: Optional[str] = Field(default=UNSET, alias="clientId")
    discovery_url: Optional[str] = Field(default=UNSET, alias="discoveryUrl")
    domain: Optional[str] = UNSET
    domain_aliases: Optional[list[str]] = Field(default=UNSET, alias="domainAliases")
    front: Optional[AkuityOrganizationV1OidcssoFrontChannel] = UNSET
    groups_scope_enabled: Optional[bool] = Field(default=UNSET, alias="groupsScopeEnabled")
    scopes: Optional[list[str]] = UNSET


class AkuityOrganizationV1OidcssoOptionsDict(TypedDict):
    back: NotRequired[AkuityOrganizationV1OidcssoBackChannelDict]
    client_id: NotRequired[str]
    discovery_url: NotRequired[str]
    domain: NotRequired[str]
    domain_aliases: NotRequired[list[str]]
    front: NotRequired[AkuityOrganizationV1OidcssoFrontChannelDict]
    groups_scope_enabled: NotRequired[bool]
    scopes: NotRequired[list[str]]
