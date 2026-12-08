from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_addon_repo import AkuityArgocdV1AddonRepo, AkuityArgocdV1AddonRepoDict


class AkuityArgocdV1ListInstanceAddonReposResponse(SdkBaseModel):
    addon_repos: Optional[list[AkuityArgocdV1AddonRepo]] = Field(default=UNSET, alias="addonRepos")


class AkuityArgocdV1ListInstanceAddonReposResponseDict(TypedDict):
    addon_repos: NotRequired[list[AkuityArgocdV1AddonRepoDict]]
