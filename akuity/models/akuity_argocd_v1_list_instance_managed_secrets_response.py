from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_managed_secret import AkuityArgocdV1ManagedSecret, AkuityArgocdV1ManagedSecretDict


class AkuityArgocdV1ListInstanceManagedSecretsResponse(SdkBaseModel):
    managed_secrets: Optional[list[AkuityArgocdV1ManagedSecret]] = Field(default=UNSET, alias="managedSecrets")


class AkuityArgocdV1ListInstanceManagedSecretsResponseDict(TypedDict):
    managed_secrets: NotRequired[list[AkuityArgocdV1ManagedSecretDict]]
