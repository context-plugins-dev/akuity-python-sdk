from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_audit_log_audit_object_audit_obj_id import (
    AkuityOrganizationV1AuditLogAuditObjectAuditObjId,
    AkuityOrganizationV1AuditLogAuditObjectAuditObjIdDict,
)
from .akuity_organization_v1_audit_log_audit_object_audit_parent_id import (
    AkuityOrganizationV1AuditLogAuditObjectAuditParentId,
    AkuityOrganizationV1AuditLogAuditObjectAuditParentIdDict,
)


class AkuityOrganizationV1AuditLogAuditObject(SdkBaseModel):
    id: Optional[AkuityOrganizationV1AuditLogAuditObjectAuditObjId] = UNSET
    parent_id: Optional[AkuityOrganizationV1AuditLogAuditObjectAuditParentId] = Field(default=UNSET, alias="parentId")
    type_: Optional[str] = Field(default=UNSET, alias="type")


class AkuityOrganizationV1AuditLogAuditObjectDict(TypedDict):
    id: NotRequired[AkuityOrganizationV1AuditLogAuditObjectAuditObjIdDict]
    parent_id: NotRequired[AkuityOrganizationV1AuditLogAuditObjectAuditParentIdDict]
    type_: NotRequired[str]
