from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_permission import AkuityOrganizationV1Permission, AkuityOrganizationV1PermissionDict


class AkuityOrganizationV1GetOrganizationPermissionsResponse(SdkBaseModel):
    permissions: Optional[list[AkuityOrganizationV1Permission]] = UNSET
    raw_permissions: Optional[str] = Field(default=UNSET, alias="rawPermissions")


class AkuityOrganizationV1GetOrganizationPermissionsResponseDict(TypedDict):
    permissions: NotRequired[list[AkuityOrganizationV1PermissionDict]]
    raw_permissions: NotRequired[str]
