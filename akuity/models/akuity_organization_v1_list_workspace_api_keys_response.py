from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_apikey_v1_api_key import AkuityApikeyV1ApiKey, AkuityApikeyV1ApiKeyDict


class AkuityOrganizationV1ListWorkspaceApiKeysResponse(SdkBaseModel):
    api_keys: Optional[list[AkuityApikeyV1ApiKey]] = Field(default=UNSET, alias="apiKeys")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityOrganizationV1ListWorkspaceApiKeysResponseDict(TypedDict):
    api_keys: NotRequired[list[AkuityApikeyV1ApiKeyDict]]
    workspace_id: NotRequired[str]
