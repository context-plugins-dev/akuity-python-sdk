from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_audit_log_archive import (
    AkuityOrganizationV1AuditLogArchive,
    AkuityOrganizationV1AuditLogArchiveDict,
)


class AkuityOrganizationV1ListAuditLogsArchivesResponse(SdkBaseModel):
    archives: Optional[list[AkuityOrganizationV1AuditLogArchive]] = UNSET
    total_archives_count: Optional[int] = Field(default=UNSET, alias="totalArchivesCount")


class AkuityOrganizationV1ListAuditLogsArchivesResponseDict(TypedDict):
    archives: NotRequired[list[AkuityOrganizationV1AuditLogArchiveDict]]
    total_archives_count: NotRequired[int]
