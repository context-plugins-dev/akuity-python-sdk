from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ResourceCustomizationConfig(SdkBaseModel):
    actions: Optional[str] = UNSET
    group: Optional[str] = UNSET
    health: Optional[str] = UNSET
    ignore_differences: Optional[str] = Field(default=UNSET, alias="ignoreDifferences")
    ignore_resource_updates: Optional[str] = Field(default=UNSET, alias="ignoreResourceUpdates")
    kind: Optional[str] = UNSET
    known_type_fields: Optional[str] = Field(default=UNSET, alias="knownTypeFields")
    use_open_libs: Optional[bool] = Field(default=UNSET, alias="useOpenLibs")


class AkuityArgocdV1ResourceCustomizationConfigDict(TypedDict):
    actions: NotRequired[str]
    group: NotRequired[str]
    health: NotRequired[str]
    ignore_differences: NotRequired[str]
    ignore_resource_updates: NotRequired[str]
    kind: NotRequired[str]
    known_type_fields: NotRequired[str]
    use_open_libs: NotRequired[bool]
