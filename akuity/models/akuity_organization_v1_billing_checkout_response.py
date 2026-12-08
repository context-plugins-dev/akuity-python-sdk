from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1BillingCheckoutResponse(SdkBaseModel):
    url: Optional[str] = UNSET


class AkuityOrganizationV1BillingCheckoutResponseDict(TypedDict):
    url: NotRequired[str]
