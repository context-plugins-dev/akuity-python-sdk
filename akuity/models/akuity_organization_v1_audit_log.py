from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_audit_log_audit_actor import (
    AkuityOrganizationV1AuditLogAuditActor,
    AkuityOrganizationV1AuditLogAuditActorDict,
)
from .akuity_organization_v1_audit_log_audit_details import (
    AkuityOrganizationV1AuditLogAuditDetails,
    AkuityOrganizationV1AuditLogAuditDetailsDict,
)
from .akuity_organization_v1_audit_log_audit_object import (
    AkuityOrganizationV1AuditLogAuditObject,
    AkuityOrganizationV1AuditLogAuditObjectDict,
)


class AkuityOrganizationV1AuditLog(SdkBaseModel):
    action: Optional[str] = UNSET
    actor: Optional[AkuityOrganizationV1AuditLogAuditActor] = UNSET
    count: Optional[int] = UNSET
    details: Optional[AkuityOrganizationV1AuditLogAuditDetails] = UNSET
    last_occurred_timestamp: Optional[str] = Field(default=UNSET, alias="lastOccurredTimestamp")
    object_: Optional[AkuityOrganizationV1AuditLogAuditObject] = Field(default=UNSET, alias="object")
    timestamp: Optional[str] = UNSET


class AkuityOrganizationV1AuditLogDict(TypedDict):
    action: NotRequired[str]
    actor: NotRequired[AkuityOrganizationV1AuditLogAuditActorDict]
    count: NotRequired[int]
    details: NotRequired[AkuityOrganizationV1AuditLogAuditDetailsDict]
    last_occurred_timestamp: NotRequired[str]
    object_: NotRequired[AkuityOrganizationV1AuditLogAuditObjectDict]
    timestamp: NotRequired[str]
