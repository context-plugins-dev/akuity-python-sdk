from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_patch_instance_notification_secret_request_value_field import (
    AkuityArgocdV1PatchInstanceNotificationSecretRequestValueField,
    AkuityArgocdV1PatchInstanceNotificationSecretRequestValueFieldDict,
)


class AkuityArgocdV1PatchInstanceNotificationSecretRequest(SdkBaseModel):
    id: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    secret: Optional[dict[str, AkuityArgocdV1PatchInstanceNotificationSecretRequestValueField]] = UNSET
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1PatchInstanceNotificationSecretRequestDict(TypedDict):
    id: NotRequired[str]
    organization_id: NotRequired[str]
    secret: NotRequired[dict[str, AkuityArgocdV1PatchInstanceNotificationSecretRequestValueFieldDict]]
    workspace_id: NotRequired[str]
