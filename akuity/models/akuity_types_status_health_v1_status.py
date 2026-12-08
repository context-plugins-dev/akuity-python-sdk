from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.akuity_types_status_health_v1_status_code import AkuityTypesStatusHealthV1StatusCodeOrStr


class AkuityTypesStatusHealthV1Status(SdkBaseModel):
    code: Optional[AkuityTypesStatusHealthV1StatusCodeOrStr] = UNSET
    message: Optional[str] = UNSET


class AkuityTypesStatusHealthV1StatusDict(TypedDict):
    code: NotRequired[AkuityTypesStatusHealthV1StatusCodeOrStr]
    message: NotRequired[str]
