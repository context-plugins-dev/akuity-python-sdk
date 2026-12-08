from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.akuity_types_status_reconciliation_v1_status_code import AkuityTypesStatusReconciliationV1StatusCodeOrStr


class AkuityTypesStatusReconciliationV1Status(SdkBaseModel):
    code: Optional[AkuityTypesStatusReconciliationV1StatusCodeOrStr] = UNSET
    message: Optional[str] = UNSET


class AkuityTypesStatusReconciliationV1StatusDict(TypedDict):
    code: NotRequired[AkuityTypesStatusReconciliationV1StatusCodeOrStr]
    message: NotRequired[str]
