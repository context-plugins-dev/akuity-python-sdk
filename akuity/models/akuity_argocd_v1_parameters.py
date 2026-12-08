from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_dynamic import AkuityArgocdV1Dynamic, AkuityArgocdV1DynamicDict
from .akuity_argocd_v1_parameter_announcement import (
    AkuityArgocdV1ParameterAnnouncement,
    AkuityArgocdV1ParameterAnnouncementDict,
)


class AkuityArgocdV1Parameters(SdkBaseModel):
    dynamic: Optional[AkuityArgocdV1Dynamic] = UNSET
    static: Optional[list[AkuityArgocdV1ParameterAnnouncement]] = UNSET


class AkuityArgocdV1ParametersDict(TypedDict):
    dynamic: NotRequired[AkuityArgocdV1DynamicDict]
    static: NotRequired[list[AkuityArgocdV1ParameterAnnouncementDict]]
