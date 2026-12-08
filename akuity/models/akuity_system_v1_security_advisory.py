from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuitySystemV1SecurityAdvisory(SdkBaseModel):
    cve_id: Optional[str] = Field(default=UNSET, alias="cveId")


class AkuitySystemV1SecurityAdvisoryDict(TypedDict):
    cve_id: NotRequired[str]
