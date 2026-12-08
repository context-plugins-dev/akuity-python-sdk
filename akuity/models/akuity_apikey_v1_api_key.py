from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .akuity_accesscontrol_v1_permissions import AkuityAccesscontrolV1Permissions, AkuityAccesscontrolV1PermissionsDict


class AkuityApikeyV1ApiKey(SdkBaseModel):
    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createTime")
    description: Optional[str] = UNSET
    expire_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expireTime")
    id: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    permissions: Optional[AkuityAccesscontrolV1Permissions] = UNSET
    secret: Optional[str] = UNSET


class AkuityApikeyV1ApiKeyDict(TypedDict):
    create_time: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    expire_time: NotRequired[RFC3339DateTime]
    id: NotRequired[str]
    organization_id: NotRequired[str]
    permissions: NotRequired[AkuityAccesscontrolV1PermissionsDict]
    secret: NotRequired[str]
