from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_patch_instance_appset_secret_request_value_field import (
    AkuityArgocdV1PatchInstanceAppsetSecretRequestValueField,
    AkuityArgocdV1PatchInstanceAppsetSecretRequestValueFieldDict,
)


class AkuityArgocdV1PatchInstanceAppsetSecretRequest(SdkBaseModel):
    id: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    secret: Optional[dict[str, AkuityArgocdV1PatchInstanceAppsetSecretRequestValueField]] = UNSET
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1PatchInstanceAppsetSecretRequestDict(TypedDict):
    id: NotRequired[str]
    organization_id: NotRequired[str]
    secret: NotRequired[dict[str, AkuityArgocdV1PatchInstanceAppsetSecretRequestValueFieldDict]]
    workspace_id: NotRequired[str]
