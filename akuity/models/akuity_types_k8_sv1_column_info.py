from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityTypesK8SV1ColumnInfo(SdkBaseModel):
    name: Optional[str] = UNSET
    title: Optional[str] = UNSET


class AkuityTypesK8SV1ColumnInfoDict(TypedDict):
    name: NotRequired[str]
    title: NotRequired[str]
