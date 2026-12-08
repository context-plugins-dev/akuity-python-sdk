from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_subscription_addon import (
    AkuityOrganizationV1SubscriptionAddon,
    AkuityOrganizationV1SubscriptionAddonDict,
)


class AkuityOrganizationV1GetAvailableAddonsResponse(SdkBaseModel):
    addons: Optional[list[AkuityOrganizationV1SubscriptionAddon]] = UNSET


class AkuityOrganizationV1GetAvailableAddonsResponseDict(TypedDict):
    addons: NotRequired[list[AkuityOrganizationV1SubscriptionAddonDict]]
