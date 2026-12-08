from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1GetTeamOidcMapResponse(SdkBaseModel):
    entries: Optional[dict[str, str]] = UNSET


class AkuityOrganizationV1GetTeamOidcMapResponseDict(TypedDict):
    entries: NotRequired[dict[str, str]]
