from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_customrole_v1_custom_role import AkuityCustomroleV1CustomRole, AkuityCustomroleV1CustomRoleDict


class AkuityCustomroleV1ListCustomRolesResponse(SdkBaseModel):
    custom_roles: Optional[list[AkuityCustomroleV1CustomRole]] = Field(default=UNSET, alias="customRoles")


class AkuityCustomroleV1ListCustomRolesResponseDict(TypedDict):
    custom_roles: NotRequired[list[AkuityCustomroleV1CustomRoleDict]]
