from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1ArgoCdAppContext(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    name: Optional[str] = UNSET
    namespace: Optional[str] = UNSET


class AkuityOrganizationV1ArgoCdAppContextDict(TypedDict):
    instance_id: NotRequired[str]
    name: NotRequired[str]
    namespace: NotRequired[str]
