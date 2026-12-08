from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuitySystemV1ListArgoCdImageUpadterVersionsResponse(SdkBaseModel):
    versions: Optional[list[str]] = UNSET


class AkuitySystemV1ListArgoCdImageUpadterVersionsResponseDict(TypedDict):
    versions: NotRequired[list[str]]
