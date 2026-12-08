from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_apikey_v1_api_key import AkuityApikeyV1ApiKey, AkuityApikeyV1ApiKeyDict


class AkuityOrganizationV1CreateWorkspaceApiKeyResponse(SdkBaseModel):
    api_key: Optional[AkuityApikeyV1ApiKey] = Field(default=UNSET, alias="apiKey")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityOrganizationV1CreateWorkspaceApiKeyResponseDict(TypedDict):
    api_key: NotRequired[AkuityApikeyV1ApiKeyDict]
    workspace_id: NotRequired[str]
