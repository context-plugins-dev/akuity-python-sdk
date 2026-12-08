from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1Permission(SdkBaseModel):
    action: Optional[str] = UNSET
    object_: Optional[str] = Field(default=UNSET, alias="object")
    resource: Optional[str] = UNSET
    role: Optional[str] = UNSET


class AkuityOrganizationV1PermissionDict(TypedDict):
    action: NotRequired[str]
    object_: NotRequired[str]
    resource: NotRequired[str]
    role: NotRequired[str]
