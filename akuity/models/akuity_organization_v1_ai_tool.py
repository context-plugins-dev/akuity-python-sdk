from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1AiTool(SdkBaseModel):
    availability_requirements: Optional[list[str]] = Field(default=UNSET, alias="availabilityRequirements")
    description: Optional[str] = UNSET
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    mutable: Optional[bool] = UNSET
    name: Optional[str] = UNSET


class AkuityOrganizationV1AiToolDict(TypedDict):
    availability_requirements: NotRequired[list[str]]
    description: NotRequired[str]
    display_name: NotRequired[str]
    mutable: NotRequired[bool]
    name: NotRequired[str]
