from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_audit_log import AkuityOrganizationV1AuditLog, AkuityOrganizationV1AuditLogDict


class AkuityExtensionV1ListAuditRecordForKargoProjectsResponse(SdkBaseModel):
    items: Optional[list[AkuityOrganizationV1AuditLog]] = UNSET
    total_count: Optional[int] = Field(default=UNSET, alias="totalCount")


class AkuityExtensionV1ListAuditRecordForKargoProjectsResponseDict(TypedDict):
    items: NotRequired[list[AkuityOrganizationV1AuditLogDict]]
    total_count: NotRequired[int]
