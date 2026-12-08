from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1RequestMfaResetRequest(SdkBaseModel):
    email: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")


class AkuityOrganizationV1RequestMfaResetRequestDict(TypedDict):
    email: NotRequired[str]
    organization_id: NotRequired[str]
