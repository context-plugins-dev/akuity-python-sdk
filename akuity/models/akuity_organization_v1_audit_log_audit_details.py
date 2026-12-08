from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1AuditLogAuditDetails(SdkBaseModel):
    action_type: Optional[str] = Field(default=UNSET, alias="actionType")
    message: Optional[str] = UNSET
    patch: Optional[str] = UNSET


class AkuityOrganizationV1AuditLogAuditDetailsDict(TypedDict):
    action_type: NotRequired[str]
    message: NotRequired[str]
    patch: NotRequired[str]
