from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AkuityOrganizationV1WorkspaceTeamMember(SdkBaseModel):
    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createTime")
    description: Optional[str] = UNSET
    id: Optional[str] = UNSET
    member_count: Optional[str] = Field(default=UNSET, alias="memberCount")
    name: Optional[str] = UNSET


class AkuityOrganizationV1WorkspaceTeamMemberDict(TypedDict):
    create_time: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    id: NotRequired[str]
    member_count: NotRequired[str]
    name: NotRequired[str]
