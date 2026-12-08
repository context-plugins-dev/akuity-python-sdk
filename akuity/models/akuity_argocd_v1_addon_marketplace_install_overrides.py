from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1AddonMarketplaceInstallOverrides(SdkBaseModel):
    clusters: Optional[list[str]] = UNSET
    envs: Optional[list[str]] = UNSET


class AkuityArgocdV1AddonMarketplaceInstallOverridesDict(TypedDict):
    clusters: NotRequired[list[str]]
    envs: NotRequired[list[str]]
