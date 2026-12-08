from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_organization_member import (
    AkuityOrganizationV1OrganizationMember,
    AkuityOrganizationV1OrganizationMemberDict,
)


class AkuityOrganizationV1ListOrganizationMembersResponse(SdkBaseModel):
    members: Optional[list[AkuityOrganizationV1OrganizationMember]] = UNSET


class AkuityOrganizationV1ListOrganizationMembersResponseDict(TypedDict):
    members: NotRequired[list[AkuityOrganizationV1OrganizationMemberDict]]
