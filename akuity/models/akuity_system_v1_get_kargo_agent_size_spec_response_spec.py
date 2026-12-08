from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuitySystemV1GetKargoAgentSizeSpecResponseSpec(SdkBaseModel):
    controller_cpu: Optional[str] = Field(default=UNSET, alias="controllerCpu")
    controller_memory: Optional[str] = Field(default=UNSET, alias="controllerMemory")


class AkuitySystemV1GetKargoAgentSizeSpecResponseSpecDict(TypedDict):
    controller_cpu: NotRequired[str]
    controller_memory: NotRequired[str]
