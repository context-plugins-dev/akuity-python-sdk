from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1IdInfo(SdkBaseModel):
    id: Optional[str] = UNSET
    name: Optional[str] = UNSET


class AkuityOrganizationV1IdInfoDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
