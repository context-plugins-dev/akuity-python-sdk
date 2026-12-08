from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1UpdateOrganizationMemberRoleRequest(SdkBaseModel):
    id: Optional[str] = UNSET
    member_id: Optional[str] = Field(default=UNSET, alias="memberId")
    role: Optional[str] = UNSET


class AkuityOrganizationV1UpdateOrganizationMemberRoleRequestDict(TypedDict):
    id: NotRequired[str]
    member_id: NotRequired[str]
    role: NotRequired[str]
