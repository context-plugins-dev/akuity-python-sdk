from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1HelmOptions(SdkBaseModel):
    pass_credentials: Optional[bool] = Field(default=UNSET, alias="passCredentials")
    release_name_template: Optional[str] = Field(default=UNSET, alias="releaseNameTemplate")
    skip_crds: Optional[bool] = Field(default=UNSET, alias="skipCrds")


class AkuityArgocdV1HelmOptionsDict(TypedDict):
    pass_credentials: NotRequired[bool]
    release_name_template: NotRequired[str]
    skip_crds: NotRequired[bool]
