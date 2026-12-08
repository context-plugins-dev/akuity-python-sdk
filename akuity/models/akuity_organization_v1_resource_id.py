from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1ResourceId(SdkBaseModel):
    api_version: Optional[str] = Field(default=UNSET, alias="apiVersion")
    kind: Optional[str] = UNSET
    name: Optional[str] = UNSET
    namespace: Optional[str] = UNSET


class AkuityOrganizationV1ResourceIdDict(TypedDict):
    api_version: NotRequired[str]
    kind: NotRequired[str]
    name: NotRequired[str]
    namespace: NotRequired[str]
