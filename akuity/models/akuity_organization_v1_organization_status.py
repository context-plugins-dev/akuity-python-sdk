from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1OrganizationStatus(SdkBaseModel):
    billing_updating: Optional[bool] = Field(default=UNSET, alias="billingUpdating")
    expiry: Optional[str] = UNSET
    state: Optional[str] = UNSET
    trial: Optional[bool] = UNSET


class AkuityOrganizationV1OrganizationStatusDict(TypedDict):
    billing_updating: NotRequired[bool]
    expiry: NotRequired[str]
    state: NotRequired[str]
    trial: NotRequired[bool]
