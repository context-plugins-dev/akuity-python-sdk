from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_audit_filters import AkuityOrganizationV1AuditFilters, AkuityOrganizationV1AuditFiltersDict


class AkuityExtensionV1ListAuditRecordForKargoProjectsRequest(SdkBaseModel):
    filters: Optional[AkuityOrganizationV1AuditFilters] = UNSET
    project_name: Optional[str] = Field(default=UNSET, alias="projectName")


class AkuityExtensionV1ListAuditRecordForKargoProjectsRequestDict(TypedDict):
    filters: NotRequired[AkuityOrganizationV1AuditFiltersDict]
    project_name: NotRequired[str]
