from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_organization_invitee import (
    AkuityOrganizationV1OrganizationInvitee,
    AkuityOrganizationV1OrganizationInviteeDict,
)


class AkuityOrganizationV1ListOrganizationInviteesResponse(SdkBaseModel):
    invitees: Optional[list[AkuityOrganizationV1OrganizationInvitee]] = UNSET


class AkuityOrganizationV1ListOrganizationInviteesResponseDict(TypedDict):
    invitees: NotRequired[list[AkuityOrganizationV1OrganizationInviteeDict]]
