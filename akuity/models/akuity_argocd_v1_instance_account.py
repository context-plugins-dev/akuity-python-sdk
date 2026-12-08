from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_instance_account_capabilities import (
    AkuityArgocdV1InstanceAccountCapabilities,
    AkuityArgocdV1InstanceAccountCapabilitiesDict,
)


class AkuityArgocdV1InstanceAccount(SdkBaseModel):
    capabilities: Optional[AkuityArgocdV1InstanceAccountCapabilities] = UNSET
    disabled: Optional[bool] = UNSET
    name: Optional[str] = UNSET


class AkuityArgocdV1InstanceAccountDict(TypedDict):
    capabilities: NotRequired[AkuityArgocdV1InstanceAccountCapabilitiesDict]
    disabled: NotRequired[bool]
    name: NotRequired[str]
