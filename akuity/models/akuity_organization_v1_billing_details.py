from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_billing_metadata import (
    AkuityOrganizationV1BillingMetadata,
    AkuityOrganizationV1BillingMetadataDict,
)
from .akuity_organization_v1_subscription_addon import (
    AkuityOrganizationV1SubscriptionAddon,
    AkuityOrganizationV1SubscriptionAddonDict,
)


class AkuityOrganizationV1BillingDetails(SdkBaseModel):
    addons: Optional[list[AkuityOrganizationV1SubscriptionAddon]] = UNSET
    billing_authority: Optional[str] = Field(default=UNSET, alias="billingAuthority")
    customer_id: Optional[str] = Field(default=UNSET, alias="customerId")
    email: Optional[str] = UNSET
    has_active_subscription: Optional[bool] = Field(default=UNSET, alias="hasActiveSubscription")
    last_four_card_digits: Optional[str] = Field(default=UNSET, alias="lastFourCardDigits")
    manual: Optional[bool] = UNSET
    metadata: Optional[AkuityOrganizationV1BillingMetadata] = UNSET


class AkuityOrganizationV1BillingDetailsDict(TypedDict):
    addons: NotRequired[list[AkuityOrganizationV1SubscriptionAddonDict]]
    billing_authority: NotRequired[str]
    customer_id: NotRequired[str]
    email: NotRequired[str]
    has_active_subscription: NotRequired[bool]
    last_four_card_digits: NotRequired[str]
    manual: NotRequired[bool]
    metadata: NotRequired[AkuityOrganizationV1BillingMetadataDict]
