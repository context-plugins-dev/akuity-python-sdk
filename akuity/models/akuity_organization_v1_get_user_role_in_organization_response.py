from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1GetUserRoleInOrganizationResponse(SdkBaseModel):
    role: Optional[str] = UNSET


class AkuityOrganizationV1GetUserRoleInOrganizationResponseDict(TypedDict):
    role: NotRequired[str]
