from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityAccesscontrolV1Permissions(SdkBaseModel):
    actions: Optional[list[str]] = UNSET
    custom_roles: Optional[list[str]] = Field(default=UNSET, alias="customRoles")
    roles: Optional[list[str]] = UNSET


class AkuityAccesscontrolV1PermissionsDict(TypedDict):
    actions: NotRequired[list[str]]
    custom_roles: NotRequired[list[str]]
    roles: NotRequired[list[str]]
