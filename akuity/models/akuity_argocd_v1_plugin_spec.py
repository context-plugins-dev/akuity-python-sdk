from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_command import AkuityArgocdV1Command, AkuityArgocdV1CommandDict
from .akuity_argocd_v1_discover import AkuityArgocdV1Discover, AkuityArgocdV1DiscoverDict
from .akuity_argocd_v1_parameters import AkuityArgocdV1Parameters, AkuityArgocdV1ParametersDict


class AkuityArgocdV1PluginSpec(SdkBaseModel):
    discover: Optional[AkuityArgocdV1Discover] = UNSET
    generate: Optional[AkuityArgocdV1Command] = UNSET
    init: Optional[AkuityArgocdV1Command] = UNSET
    parameters: Optional[AkuityArgocdV1Parameters] = UNSET
    preserve_file_mode: Optional[bool] = Field(default=UNSET, alias="preserveFileMode")
    version: Optional[str] = UNSET


class AkuityArgocdV1PluginSpecDict(TypedDict):
    discover: NotRequired[AkuityArgocdV1DiscoverDict]
    generate: NotRequired[AkuityArgocdV1CommandDict]
    init: NotRequired[AkuityArgocdV1CommandDict]
    parameters: NotRequired[AkuityArgocdV1ParametersDict]
    preserve_file_mode: NotRequired[bool]
    version: NotRequired[str]
