from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1UpdateTeamOidcMapRequest(SdkBaseModel):
    entries: Optional[dict[str, str]] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")


class AkuityOrganizationV1UpdateTeamOidcMapRequestDict(TypedDict):
    entries: NotRequired[dict[str, str]]
    organization_id: NotRequired[str]
