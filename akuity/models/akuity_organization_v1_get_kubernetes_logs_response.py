from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1GetKubernetesLogsResponse(SdkBaseModel):
    container_name: Optional[str] = Field(default=UNSET, alias="containerName")
    content: Optional[str] = UNSET
    last: Optional[bool] = UNSET
    pod_name: Optional[str] = Field(default=UNSET, alias="podName")
    timestamp: Optional[str] = UNSET


class AkuityOrganizationV1GetKubernetesLogsResponseDict(TypedDict):
    container_name: NotRequired[str]
    content: NotRequired[str]
    last: NotRequired[bool]
    pod_name: NotRequired[str]
    timestamp: NotRequired[str]
