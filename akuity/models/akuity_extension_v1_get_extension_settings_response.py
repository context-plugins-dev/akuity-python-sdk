from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_akuity_intelligence import AkuityKargoV1AkuityIntelligence, AkuityKargoV1AkuityIntelligenceDict


class AkuityExtensionV1GetExtensionSettingsResponse(SdkBaseModel):
    akuity_intelligence: Optional[AkuityKargoV1AkuityIntelligence] = Field(default=UNSET, alias="akuityIntelligence")
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")


class AkuityExtensionV1GetExtensionSettingsResponseDict(TypedDict):
    akuity_intelligence: NotRequired[AkuityKargoV1AkuityIntelligenceDict]
    instance_id: NotRequired[str]
    organization_id: NotRequired[str]
