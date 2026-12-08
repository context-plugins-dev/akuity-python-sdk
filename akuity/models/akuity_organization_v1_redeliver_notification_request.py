from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1RedeliverNotificationRequest(SdkBaseModel):
    config_id: Optional[str] = Field(default=UNSET, alias="configId")
    id: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")


class AkuityOrganizationV1RedeliverNotificationRequestDict(TypedDict):
    config_id: NotRequired[str]
    id: NotRequired[str]
    organization_id: NotRequired[str]
