from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_addon_repo import AkuityArgocdV1AddonRepo, AkuityArgocdV1AddonRepoDict


class AkuityArgocdV1RefreshInstanceAddonRepoResponse(SdkBaseModel):
    addon_repo: Optional[AkuityArgocdV1AddonRepo] = Field(default=UNSET, alias="addonRepo")


class AkuityArgocdV1RefreshInstanceAddonRepoResponseDict(TypedDict):
    addon_repo: NotRequired[AkuityArgocdV1AddonRepoDict]
