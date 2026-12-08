from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_system_v1_ak_version import AkuitySystemV1AkVersion, AkuitySystemV1AkVersionDict
from .akuity_system_v1_security_advisory import AkuitySystemV1SecurityAdvisory, AkuitySystemV1SecurityAdvisoryDict


class AkuitySystemV1ComponentVersion(SdkBaseModel):
    ak_versions: Optional[list[AkuitySystemV1AkVersion]] = Field(default=UNSET, alias="akVersions")
    label: Optional[str] = UNSET
    security_advisories: Optional[list[AkuitySystemV1SecurityAdvisory]] = Field(
        default=UNSET, alias="securityAdvisories"
    )
    version: Optional[str] = UNSET


class AkuitySystemV1ComponentVersionDict(TypedDict):
    ak_versions: NotRequired[list[AkuitySystemV1AkVersionDict]]
    label: NotRequired[str]
    security_advisories: NotRequired[list[AkuitySystemV1SecurityAdvisoryDict]]
    version: NotRequired[str]
