from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_accesscontrol_v1_permissions import AkuityAccesscontrolV1Permissions, AkuityAccesscontrolV1PermissionsDict


class AkuityOrganizationV1CreateOrganizationApiKeyRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    expire_in_duration: Optional[str] = Field(default=UNSET, alias="expireInDuration")
    id: Optional[str] = UNSET
    permissions: Optional[AkuityAccesscontrolV1Permissions] = UNSET


class AkuityOrganizationV1CreateOrganizationApiKeyRequestDict(TypedDict):
    description: NotRequired[str]
    expire_in_duration: NotRequired[str]
    id: NotRequired[str]
    permissions: NotRequired[AkuityAccesscontrolV1PermissionsDict]
