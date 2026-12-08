from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1AiCustomModel(SdkBaseModel):
    api_base: Optional[str] = Field(default=UNSET, alias="apiBase")
    api_key: Optional[str] = Field(default=UNSET, alias="apiKey")
    models: Optional[list[str]] = UNSET
    prefix_id: Optional[str] = Field(default=UNSET, alias="prefixId")
    provider: Optional[str] = UNSET


class AkuityOrganizationV1AiCustomModelDict(TypedDict):
    api_base: NotRequired[str]
    api_key: NotRequired[str]
    models: NotRequired[list[str]]
    prefix_id: NotRequired[str]
    provider: NotRequired[str]
