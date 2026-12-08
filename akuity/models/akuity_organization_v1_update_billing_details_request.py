from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_billing_details import (
    AkuityOrganizationV1BillingDetails,
    AkuityOrganizationV1BillingDetailsDict,
)


class AkuityOrganizationV1UpdateBillingDetailsRequest(SdkBaseModel):
    billing_details: Optional[AkuityOrganizationV1BillingDetails] = Field(default=UNSET, alias="billingDetails")
    id: Optional[str] = UNSET


class AkuityOrganizationV1UpdateBillingDetailsRequestDict(TypedDict):
    billing_details: NotRequired[AkuityOrganizationV1BillingDetailsDict]
    id: NotRequired[str]
