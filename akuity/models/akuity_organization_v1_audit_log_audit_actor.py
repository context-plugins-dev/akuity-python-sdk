from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1AuditLogAuditActor(SdkBaseModel):
    id: Optional[str] = UNSET
    ip: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")


class AkuityOrganizationV1AuditLogAuditActorDict(TypedDict):
    id: NotRequired[str]
    ip: NotRequired[str]
    type_: NotRequired[str]
