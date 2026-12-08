from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1GetInstanceNotificationCatalogResponse(SdkBaseModel):
    catalog: Optional[dict[str, str]] = UNSET


class AkuityArgocdV1GetInstanceNotificationCatalogResponseDict(TypedDict):
    catalog: NotRequired[dict[str, str]]
