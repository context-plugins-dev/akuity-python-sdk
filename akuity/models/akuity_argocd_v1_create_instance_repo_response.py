from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_repository import AkuityArgocdV1Repository, AkuityArgocdV1RepositoryDict


class AkuityArgocdV1CreateInstanceRepoResponse(SdkBaseModel):
    repo: Optional[AkuityArgocdV1Repository] = UNSET


class AkuityArgocdV1CreateInstanceRepoResponseDict(TypedDict):
    repo: NotRequired[AkuityArgocdV1RepositoryDict]
