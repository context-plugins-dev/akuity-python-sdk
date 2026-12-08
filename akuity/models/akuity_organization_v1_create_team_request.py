from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1CreateTeamRequest(SdkBaseModel):
    custom_roles: Optional[list[str]] = Field(default=UNSET, alias="customRoles")
    description: Optional[str] = UNSET
    name: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")


class AkuityOrganizationV1CreateTeamRequestDict(TypedDict):
    custom_roles: NotRequired[list[str]]
    description: NotRequired[str]
    name: NotRequired[str]
    organization_id: NotRequired[str]
