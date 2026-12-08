from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1MfaSettings(SdkBaseModel):
    enabled: Optional[bool] = UNSET


class AkuityOrganizationV1MfaSettingsDict(TypedDict):
    enabled: NotRequired[bool]
