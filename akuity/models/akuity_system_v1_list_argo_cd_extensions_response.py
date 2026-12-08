from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_system_v1_extension_info import AkuitySystemV1ExtensionInfo, AkuitySystemV1ExtensionInfoDict


class AkuitySystemV1ListArgoCdExtensionsResponse(SdkBaseModel):
    extensions: Optional[list[AkuitySystemV1ExtensionInfo]] = UNSET


class AkuitySystemV1ListArgoCdExtensionsResponseDict(TypedDict):
    extensions: NotRequired[list[AkuitySystemV1ExtensionInfoDict]]
