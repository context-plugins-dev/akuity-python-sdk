from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityKargoV1KargoAgentCustomization(SdkBaseModel):
    auto_upgrade_disabled: Optional[bool] = Field(default=UNSET, alias="autoUpgradeDisabled")
    kustomization: Optional[dict[str, Any]] = UNSET


class AkuityKargoV1KargoAgentCustomizationDict(TypedDict):
    auto_upgrade_disabled: NotRequired[bool]
    kustomization: NotRequired[dict[str, Any]]
