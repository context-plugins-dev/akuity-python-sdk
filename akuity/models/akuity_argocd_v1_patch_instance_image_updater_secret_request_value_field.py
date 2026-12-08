from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1PatchInstanceImageUpdaterSecretRequestValueField(SdkBaseModel):
    value: Optional[str] = UNSET


class AkuityArgocdV1PatchInstanceImageUpdaterSecretRequestValueFieldDict(TypedDict):
    value: NotRequired[str]
