from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .google_type_date import GoogleTypeDate, GoogleTypeDateDict


class AkuityOrganizationV1AuditLogArchive(SdkBaseModel):
    end_date: Optional[GoogleTypeDate] = Field(default=UNSET, alias="endDate")
    presigned_url: Optional[str] = Field(default=UNSET, alias="presignedUrl")
    presigned_url_expiration: Optional[str] = Field(default=UNSET, alias="presignedUrlExpiration")
    records: Optional[int] = UNSET
    start_date: Optional[GoogleTypeDate] = Field(default=UNSET, alias="startDate")


class AkuityOrganizationV1AuditLogArchiveDict(TypedDict):
    end_date: NotRequired[GoogleTypeDateDict]
    presigned_url: NotRequired[str]
    presigned_url_expiration: NotRequired[str]
    records: NotRequired[int]
    start_date: NotRequired[GoogleTypeDateDict]
