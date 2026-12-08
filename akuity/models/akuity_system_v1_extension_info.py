from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_system_v1_extension_info_extension_version import (
    AkuitySystemV1ExtensionInfoExtensionVersion,
    AkuitySystemV1ExtensionInfoExtensionVersionDict,
)


class AkuitySystemV1ExtensionInfo(SdkBaseModel):
    description: Optional[str] = UNSET
    home: Optional[str] = UNSET
    icon: Optional[str] = UNSET
    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    versions: Optional[list[AkuitySystemV1ExtensionInfoExtensionVersion]] = UNSET


class AkuitySystemV1ExtensionInfoDict(TypedDict):
    description: NotRequired[str]
    home: NotRequired[str]
    icon: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    versions: NotRequired[list[AkuitySystemV1ExtensionInfoExtensionVersionDict]]
