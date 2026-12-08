from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1Plan(SdkBaseModel):
    deprecated: Optional[bool] = UNSET
    name: Optional[str] = UNSET


class AkuityOrganizationV1PlanDict(TypedDict):
    deprecated: NotRequired[bool]
    name: NotRequired[str]
