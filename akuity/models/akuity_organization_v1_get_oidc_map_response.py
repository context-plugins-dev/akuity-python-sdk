from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1GetOidcMapResponse(SdkBaseModel):
    entries: Optional[dict[str, str]] = UNSET


class AkuityOrganizationV1GetOidcMapResponseDict(TypedDict):
    entries: NotRequired[dict[str, str]]
