from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityApikeyV1RegenerateApiKeySecretRequest(SdkBaseModel):
    expiry: Optional[str] = UNSET
    id: Optional[str] = UNSET


class AkuityApikeyV1RegenerateApiKeySecretRequestDict(TypedDict):
    expiry: NotRequired[str]
    id: NotRequired[str]
