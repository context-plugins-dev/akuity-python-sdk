from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .akuity_organization_v1_image_cve import AkuityOrganizationV1ImageCve, AkuityOrganizationV1ImageCveDict


class AkuityOrganizationV1ImageCveScanResult(SdkBaseModel):
    cve_count: Optional[int] = Field(default=UNSET, alias="cveCount")
    cve_last_scan_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="cveLastScanTime")
    cves: Optional[list[AkuityOrganizationV1ImageCve]] = UNSET


class AkuityOrganizationV1ImageCveScanResultDict(TypedDict):
    cve_count: NotRequired[int]
    cve_last_scan_time: NotRequired[RFC3339DateTime]
    cves: NotRequired[list[AkuityOrganizationV1ImageCveDict]]
