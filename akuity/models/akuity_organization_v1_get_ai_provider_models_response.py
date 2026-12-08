from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1GetAiProviderModelsResponse(SdkBaseModel):
    models: Optional[list[str]] = UNSET


class AkuityOrganizationV1GetAiProviderModelsResponseDict(TypedDict):
    models: NotRequired[list[str]]
