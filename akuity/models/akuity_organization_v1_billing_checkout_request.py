from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_subscription_addon import (
    AkuityOrganizationV1SubscriptionAddon,
    AkuityOrganizationV1SubscriptionAddonDict,
)


class AkuityOrganizationV1BillingCheckoutRequest(SdkBaseModel):
    addons: Optional[list[AkuityOrganizationV1SubscriptionAddon]] = UNSET
    billing_email: Optional[str] = Field(default=UNSET, alias="billingEmail")
    billing_name: Optional[str] = Field(default=UNSET, alias="billingName")
    id: Optional[str] = UNSET
    plan: Optional[str] = UNSET


class AkuityOrganizationV1BillingCheckoutRequestDict(TypedDict):
    addons: NotRequired[list[AkuityOrganizationV1SubscriptionAddonDict]]
    billing_email: NotRequired[str]
    billing_name: NotRequired[str]
    id: NotRequired[str]
    plan: NotRequired[str]
