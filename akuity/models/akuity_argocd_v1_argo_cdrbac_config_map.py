from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_overlay_policy import AkuityArgocdV1OverlayPolicy, AkuityArgocdV1OverlayPolicyDict


class AkuityArgocdV1ArgoCdrbacConfigMap(SdkBaseModel):
    default_policy: Optional[str] = Field(default=UNSET, alias="defaultPolicy")
    overlay_policies: Optional[list[AkuityArgocdV1OverlayPolicy]] = Field(default=UNSET, alias="overlayPolicies")
    policy_csv: Optional[str] = Field(default=UNSET, alias="policyCsv")
    scopes: Optional[list[str]] = UNSET


class AkuityArgocdV1ArgoCdrbacConfigMapDict(TypedDict):
    default_policy: NotRequired[str]
    overlay_policies: NotRequired[list[AkuityArgocdV1OverlayPolicyDict]]
    policy_csv: NotRequired[str]
    scopes: NotRequired[list[str]]
