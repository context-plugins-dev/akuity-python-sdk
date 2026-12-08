from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AkuityArgocdV1CertificateStatus(SdkBaseModel):
    cname_not_set_since: Optional[RFC3339DateTime] = Field(default=UNSET, alias="cnameNotSetSince")
    is_cname_set: Optional[bool] = Field(default=UNSET, alias="isCnameSet")
    is_issued: Optional[bool] = Field(default=UNSET, alias="isIssued")
    message: Optional[str] = UNSET


class AkuityArgocdV1CertificateStatusDict(TypedDict):
    cname_not_set_since: NotRequired[RFC3339DateTime]
    is_cname_set: NotRequired[bool]
    is_issued: NotRequired[bool]
    message: NotRequired[str]
