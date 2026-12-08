from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1AuditLogAuditObjectAuditParentId(SdkBaseModel):
    application_name: Optional[str] = Field(default=UNSET, alias="applicationName")
    name: Optional[str] = UNSET
    parent_name: Optional[str] = Field(default=UNSET, alias="parentName")


class AkuityOrganizationV1AuditLogAuditObjectAuditParentIdDict(TypedDict):
    application_name: NotRequired[str]
    name: NotRequired[str]
    parent_name: NotRequired[str]
