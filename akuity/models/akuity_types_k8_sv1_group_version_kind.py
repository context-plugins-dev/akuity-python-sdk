from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityTypesK8SV1GroupVersionKind(SdkBaseModel):
    group: Optional[str] = UNSET
    kind: Optional[str] = UNSET
    version: Optional[str] = UNSET


class AkuityTypesK8SV1GroupVersionKindDict(TypedDict):
    group: NotRequired[str]
    kind: NotRequired[str]
    version: NotRequired[str]
