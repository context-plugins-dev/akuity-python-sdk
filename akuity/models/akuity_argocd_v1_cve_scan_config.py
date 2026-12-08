from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1CveScanConfig(SdkBaseModel):
    rescan_interval: Optional[str] = Field(default=UNSET, alias="rescanInterval")
    scan_enabled: Optional[bool] = Field(default=UNSET, alias="scanEnabled")


class AkuityArgocdV1CveScanConfigDict(TypedDict):
    rescan_interval: NotRequired[str]
    scan_enabled: NotRequired[bool]
