from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_organization import AkuityOrganizationV1Organization, AkuityOrganizationV1OrganizationDict


class AkuityOrganizationV1GetOrganizationResponse(SdkBaseModel):
    organization: Optional[AkuityOrganizationV1Organization] = UNSET


class AkuityOrganizationV1GetOrganizationResponseDict(TypedDict):
    organization: NotRequired[AkuityOrganizationV1OrganizationDict]
