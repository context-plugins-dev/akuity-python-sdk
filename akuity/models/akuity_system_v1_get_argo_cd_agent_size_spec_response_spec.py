from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuitySystemV1GetArgoCdAgentSizeSpecResponseSpec(SdkBaseModel):
    controller_cpu: Optional[str] = Field(default=UNSET, alias="controllerCpu")
    controller_memory: Optional[str] = Field(default=UNSET, alias="controllerMemory")
    repo_server_cpu: Optional[str] = Field(default=UNSET, alias="repoServerCpu")
    repo_server_memory: Optional[str] = Field(default=UNSET, alias="repoServerMemory")
    repo_server_replicas: Optional[int] = Field(default=UNSET, alias="repoServerReplicas")


class AkuitySystemV1GetArgoCdAgentSizeSpecResponseSpecDict(TypedDict):
    controller_cpu: NotRequired[str]
    controller_memory: NotRequired[str]
    repo_server_cpu: NotRequired[str]
    repo_server_memory: NotRequired[str]
    repo_server_replicas: NotRequired[int]
