from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1KargoProjectContext(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    name: Optional[str] = UNSET


class AkuityOrganizationV1KargoProjectContextDict(TypedDict):
    instance_id: NotRequired[str]
    name: NotRequired[str]
