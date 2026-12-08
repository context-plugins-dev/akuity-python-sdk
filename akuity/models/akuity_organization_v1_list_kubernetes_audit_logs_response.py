from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_audit_log import AkuityOrganizationV1AuditLog, AkuityOrganizationV1AuditLogDict


class AkuityOrganizationV1ListKubernetesAuditLogsResponse(SdkBaseModel):
    count: Optional[int] = UNSET
    items: Optional[list[AkuityOrganizationV1AuditLog]] = UNSET


class AkuityOrganizationV1ListKubernetesAuditLogsResponseDict(TypedDict):
    count: NotRequired[int]
    items: NotRequired[list[AkuityOrganizationV1AuditLogDict]]
