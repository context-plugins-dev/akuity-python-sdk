from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_image_cve_scan_result import (
    AkuityOrganizationV1ImageCveScanResult,
    AkuityOrganizationV1ImageCveScanResultDict,
)


class AkuityOrganizationV1Image(SdkBaseModel):
    container_count: Optional[int] = Field(default=UNSET, alias="containerCount")
    cve_scan_result: Optional[AkuityOrganizationV1ImageCveScanResult] = Field(default=UNSET, alias="cveScanResult")
    digest: Optional[str] = UNSET
    name: Optional[str] = UNSET
    tag: Optional[str] = UNSET


class AkuityOrganizationV1ImageDict(TypedDict):
    container_count: NotRequired[int]
    cve_scan_result: NotRequired[AkuityOrganizationV1ImageCveScanResultDict]
    digest: NotRequired[str]
    name: NotRequired[str]
    tag: NotRequired[str]
