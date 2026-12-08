from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1UpdateOidcMapRequest(SdkBaseModel):
    entries: Optional[dict[str, str]] = UNSET
    id: Optional[str] = UNSET


class AkuityOrganizationV1UpdateOidcMapRequestDict(TypedDict):
    entries: NotRequired[dict[str, str]]
    id: NotRequired[str]
