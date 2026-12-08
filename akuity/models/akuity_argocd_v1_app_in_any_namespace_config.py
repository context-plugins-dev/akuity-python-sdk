from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1AppInAnyNamespaceConfig(SdkBaseModel):
    enabled: Optional[bool] = UNSET


class AkuityArgocdV1AppInAnyNamespaceConfigDict(TypedDict):
    enabled: NotRequired[bool]
