from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_system_v1_name_config import AkuitySystemV1NameConfig, AkuitySystemV1NameConfigDict


class AkuitySystemV1GetSettingsResponse(SdkBaseModel):
    billing_enabled: Optional[bool] = Field(default=UNSET, alias="billingEnabled")
    capabilities: Optional[list[str]] = UNSET
    domain_suffix: Optional[str] = Field(default=UNSET, alias="domainSuffix")
    env: Optional[str] = UNSET
    instance_sub_domains_enabled: Optional[bool] = Field(default=UNSET, alias="instanceSubDomainsEnabled")
    max_invitation_email_per_batch_count: Optional[str] = Field(default=UNSET, alias="maxInvitationEmailPerBatchCount")
    name_config: Optional[AkuitySystemV1NameConfig] = Field(default=UNSET, alias="nameConfig")
    self_hosted: Optional[bool] = Field(default=UNSET, alias="selfHosted")
    sentry_dsn: Optional[str] = Field(default=UNSET, alias="sentryDsn")
    stripe_customer_portal_url: Optional[str] = Field(default=UNSET, alias="stripeCustomerPortalUrl")


class AkuitySystemV1GetSettingsResponseDict(TypedDict):
    billing_enabled: NotRequired[bool]
    capabilities: NotRequired[list[str]]
    domain_suffix: NotRequired[str]
    env: NotRequired[str]
    instance_sub_domains_enabled: NotRequired[bool]
    max_invitation_email_per_batch_count: NotRequired[str]
    name_config: NotRequired[AkuitySystemV1NameConfigDict]
    self_hosted: NotRequired[bool]
    sentry_dsn: NotRequired[str]
    stripe_customer_portal_url: NotRequired[str]
