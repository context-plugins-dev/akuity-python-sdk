from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_apikey_v1_api_key import AkuityApikeyV1ApiKey, AkuityApikeyV1ApiKeyDict


class AkuityApikeyV1RegenerateWorkspaceApiKeySecretResponse(SdkBaseModel):
    api_key: Optional[AkuityApikeyV1ApiKey] = Field(default=UNSET, alias="apiKey")


class AkuityApikeyV1RegenerateWorkspaceApiKeySecretResponseDict(TypedDict):
    api_key: NotRequired[AkuityApikeyV1ApiKeyDict]
