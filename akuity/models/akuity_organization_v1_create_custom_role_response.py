from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_custom_role import AkuityOrganizationV1CustomRole, AkuityOrganizationV1CustomRoleDict


class AkuityOrganizationV1CreateCustomRoleResponse(SdkBaseModel):
    custom_role: Optional[AkuityOrganizationV1CustomRole] = Field(default=UNSET, alias="customRole")


class AkuityOrganizationV1CreateCustomRoleResponseDict(TypedDict):
    custom_role: NotRequired[AkuityOrganizationV1CustomRoleDict]
