from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_organization import AkuityOrganizationV1Organization, AkuityOrganizationV1OrganizationDict


class AkuityOrganizationV1ListAuthenticatedUserOrganizationsResponse(SdkBaseModel):
    organizations: Optional[list[AkuityOrganizationV1Organization]] = UNSET


class AkuityOrganizationV1ListAuthenticatedUserOrganizationsResponseDict(TypedDict):
    organizations: NotRequired[list[AkuityOrganizationV1OrganizationDict]]
