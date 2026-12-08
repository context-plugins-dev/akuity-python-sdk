from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_resource_customization_config import (
    AkuityArgocdV1ResourceCustomizationConfig,
    AkuityArgocdV1ResourceCustomizationConfigDict,
)


class AkuityArgocdV1GetInstanceResourceCustomizationsResponse(SdkBaseModel):
    ignore_resource_updates_enabled: Optional[bool] = Field(default=UNSET, alias="ignoreResourceUpdatesEnabled")
    resource_customizations: Optional[list[AkuityArgocdV1ResourceCustomizationConfig]] = Field(
        default=UNSET, alias="resourceCustomizations"
    )


class AkuityArgocdV1GetInstanceResourceCustomizationsResponseDict(TypedDict):
    ignore_resource_updates_enabled: NotRequired[bool]
    resource_customizations: NotRequired[list[AkuityArgocdV1ResourceCustomizationConfigDict]]
