from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1AuditLogAuditObjectAuditObjId(SdkBaseModel):
    group: Optional[str] = UNSET
    kind: Optional[str] = UNSET
    name: Optional[str] = UNSET


class AkuityOrganizationV1AuditLogAuditObjectAuditObjIdDict(TypedDict):
    group: NotRequired[str]
    kind: NotRequired[str]
    name: NotRequired[str]
