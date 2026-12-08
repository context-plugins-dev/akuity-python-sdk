from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1IncidentConfig(SdkBaseModel):
    resolved: Optional[bool] = UNSET


class AkuityOrganizationV1IncidentConfigDict(TypedDict):
    resolved: NotRequired[bool]
