from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1AppsetPolicy(SdkBaseModel):
    override_policy: Optional[bool] = Field(default=UNSET, alias="overridePolicy")
    policy: Optional[str] = UNSET


class AkuityArgocdV1AppsetPolicyDict(TypedDict):
    override_policy: NotRequired[bool]
    policy: NotRequired[str]
