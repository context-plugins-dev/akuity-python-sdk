from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1CancelSubscriptionRequest(SdkBaseModel):
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")


class AkuityOrganizationV1CancelSubscriptionRequestDict(TypedDict):
    organization_id: NotRequired[str]
