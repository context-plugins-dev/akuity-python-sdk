from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.akuity_argocd_v1_on_conflict_action import AkuityArgocdV1OnConflictActionOrStr


class AkuityArgocdV1AppCreationOptions(SdkBaseModel):
    on_conflict: Optional[AkuityArgocdV1OnConflictActionOrStr] = Field(default=UNSET, alias="onConflict")


class AkuityArgocdV1AppCreationOptionsDict(TypedDict):
    on_conflict: NotRequired[AkuityArgocdV1OnConflictActionOrStr]
