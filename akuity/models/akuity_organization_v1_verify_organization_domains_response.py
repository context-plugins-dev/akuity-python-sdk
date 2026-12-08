from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_domain_verification import (
    AkuityOrganizationV1DomainVerification,
    AkuityOrganizationV1DomainVerificationDict,
)


class AkuityOrganizationV1VerifyOrganizationDomainsResponse(SdkBaseModel):
    domains: Optional[list[AkuityOrganizationV1DomainVerification]] = UNSET


class AkuityOrganizationV1VerifyOrganizationDomainsResponseDict(TypedDict):
    domains: NotRequired[list[AkuityOrganizationV1DomainVerificationDict]]
