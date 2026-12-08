from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_custom_role import AkuityOrganizationV1CustomRole, AkuityOrganizationV1CustomRoleDict


class AkuityOrganizationV1ListCustomRolesResponse(SdkBaseModel):
    custom_roles: Optional[list[AkuityOrganizationV1CustomRole]] = Field(default=UNSET, alias="customRoles")
    total_count: Optional[str] = Field(default=UNSET, alias="totalCount")


class AkuityOrganizationV1ListCustomRolesResponseDict(TypedDict):
    custom_roles: NotRequired[list[AkuityOrganizationV1CustomRoleDict]]
    total_count: NotRequired[str]
