from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1CustomRole(SdkBaseModel):
    description: Optional[str] = UNSET
    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    policy: Optional[str] = UNSET


class AkuityOrganizationV1CustomRoleDict(TypedDict):
    description: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    policy: NotRequired[str]
