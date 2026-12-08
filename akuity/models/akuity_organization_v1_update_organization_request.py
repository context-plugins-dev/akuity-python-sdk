from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_ai_settings import AkuityOrganizationV1AiSettings, AkuityOrganizationV1AiSettingsDict
from .akuity_organization_v1_mfa_settings import AkuityOrganizationV1MfaSettings, AkuityOrganizationV1MfaSettingsDict


class AkuityOrganizationV1UpdateOrganizationRequest(SdkBaseModel):
    ai: Optional[AkuityOrganizationV1AiSettings] = UNSET
    id: Optional[str] = UNSET
    mfa: Optional[AkuityOrganizationV1MfaSettings] = UNSET
    name: Optional[str] = UNSET


class AkuityOrganizationV1UpdateOrganizationRequestDict(TypedDict):
    ai: NotRequired[AkuityOrganizationV1AiSettingsDict]
    id: NotRequired[str]
    mfa: NotRequired[AkuityOrganizationV1MfaSettingsDict]
    name: NotRequired[str]
