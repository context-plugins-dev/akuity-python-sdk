from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1UpdateCustomRoleRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    policy: Optional[str] = UNSET


class AkuityOrganizationV1UpdateCustomRoleRequestDict(TypedDict):
    description: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    organization_id: NotRequired[str]
    policy: NotRequired[str]
