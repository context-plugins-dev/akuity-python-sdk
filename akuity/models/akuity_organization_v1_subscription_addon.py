from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1SubscriptionAddon(SdkBaseModel):
    description: Optional[str] = UNSET
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    included_quantity: Optional[int] = Field(default=UNSET, alias="includedQuantity")
    maximum_quantity: Optional[int] = Field(default=UNSET, alias="maximumQuantity")
    minimum_quantity: Optional[int] = Field(default=UNSET, alias="minimumQuantity")
    name: Optional[str] = UNSET
    quantity: Optional[int] = UNSET
    unit_price: Optional[int] = Field(default=UNSET, alias="unitPrice")


class AkuityOrganizationV1SubscriptionAddonDict(TypedDict):
    description: NotRequired[str]
    display_name: NotRequired[str]
    included_quantity: NotRequired[int]
    maximum_quantity: NotRequired[int]
    minimum_quantity: NotRequired[int]
    name: NotRequired[str]
    quantity: NotRequired[int]
    unit_price: NotRequired[int]
