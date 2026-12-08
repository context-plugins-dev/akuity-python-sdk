from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1ImageCve(SdkBaseModel):
    description: Optional[str] = UNSET
    fixed_version: Optional[str] = Field(default=UNSET, alias="fixedVersion")
    installed_version: Optional[str] = Field(default=UNSET, alias="installedVersion")
    primary_url: Optional[str] = Field(default=UNSET, alias="primaryUrl")
    severity: Optional[str] = UNSET
    status: Optional[str] = UNSET
    title: Optional[str] = UNSET
    vulnerability_id: Optional[str] = Field(default=UNSET, alias="vulnerabilityId")


class AkuityOrganizationV1ImageCveDict(TypedDict):
    description: NotRequired[str]
    fixed_version: NotRequired[str]
    installed_version: NotRequired[str]
    primary_url: NotRequired[str]
    severity: NotRequired[str]
    status: NotRequired[str]
    title: NotRequired[str]
    vulnerability_id: NotRequired[str]
