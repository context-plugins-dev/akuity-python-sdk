from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_user_mfa_status import (
    AkuityOrganizationV1UserMfaStatus,
    AkuityOrganizationV1UserMfaStatusDict,
)


class AkuityOrganizationV1ListUsersMfaStatusResponse(SdkBaseModel):
    user_mfa_status: Optional[list[AkuityOrganizationV1UserMfaStatus]] = Field(default=UNSET, alias="userMfaStatus")


class AkuityOrganizationV1ListUsersMfaStatusResponseDict(TypedDict):
    user_mfa_status: NotRequired[list[AkuityOrganizationV1UserMfaStatusDict]]
