from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1CreateOrganizationRequest(SdkBaseModel):
    name: Optional[str] = UNSET


class AkuityOrganizationV1CreateOrganizationRequestDict(TypedDict):
    name: NotRequired[str]
