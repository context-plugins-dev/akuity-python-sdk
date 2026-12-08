from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_accesscontrol_v1_permissions import AkuityAccesscontrolV1Permissions, AkuityAccesscontrolV1PermissionsDict


class AkuityOrganizationV1CreateWorkspaceApiKeyRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    expire_in_duration: Optional[str] = Field(default=UNSET, alias="expireInDuration")
    id: Optional[str] = UNSET
    permissions: Optional[AkuityAccesscontrolV1Permissions] = UNSET
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityOrganizationV1CreateWorkspaceApiKeyRequestDict(TypedDict):
    description: NotRequired[str]
    expire_in_duration: NotRequired[str]
    id: NotRequired[str]
    permissions: NotRequired[AkuityAccesscontrolV1PermissionsDict]
    workspace_id: NotRequired[str]
