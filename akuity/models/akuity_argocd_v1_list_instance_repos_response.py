from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_repository import AkuityArgocdV1Repository, AkuityArgocdV1RepositoryDict


class AkuityArgocdV1ListInstanceReposResponse(SdkBaseModel):
    repos: Optional[list[AkuityArgocdV1Repository]] = UNSET


class AkuityArgocdV1ListInstanceReposResponseDict(TypedDict):
    repos: NotRequired[list[AkuityArgocdV1RepositoryDict]]
