from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_instance_account import AkuityArgocdV1InstanceAccount, AkuityArgocdV1InstanceAccountDict


class AkuityArgocdV1UpsertInstanceAccountResponse(SdkBaseModel):
    account: Optional[AkuityArgocdV1InstanceAccount] = UNSET


class AkuityArgocdV1UpsertInstanceAccountResponseDict(TypedDict):
    account: NotRequired[AkuityArgocdV1InstanceAccountDict]
