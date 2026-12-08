from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1ArgoCdInstanceContext(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")


class AkuityOrganizationV1ArgoCdInstanceContextDict(TypedDict):
    instance_id: NotRequired[str]
