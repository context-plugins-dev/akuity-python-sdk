from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_customrole_v1_custom_role import AkuityCustomroleV1CustomRole, AkuityCustomroleV1CustomRoleDict


class AkuityCustomroleV1CreateCustomRoleResponse(SdkBaseModel):
    custom_role: Optional[AkuityCustomroleV1CustomRole] = Field(default=UNSET, alias="customRole")


class AkuityCustomroleV1CreateCustomRoleResponseDict(TypedDict):
    custom_role: NotRequired[AkuityCustomroleV1CustomRoleDict]
