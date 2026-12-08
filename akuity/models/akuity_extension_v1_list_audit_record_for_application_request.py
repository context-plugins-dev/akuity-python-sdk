from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_audit_filters import AkuityOrganizationV1AuditFilters, AkuityOrganizationV1AuditFiltersDict


class AkuityExtensionV1ListAuditRecordForApplicationRequest(SdkBaseModel):
    filters: Optional[AkuityOrganizationV1AuditFilters] = UNSET


class AkuityExtensionV1ListAuditRecordForApplicationRequestDict(TypedDict):
    filters: NotRequired[AkuityOrganizationV1AuditFiltersDict]
