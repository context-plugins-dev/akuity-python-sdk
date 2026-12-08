from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_addon_error_list import AkuityArgocdV1AddonErrorList, AkuityArgocdV1AddonErrorListDict


class AkuityArgocdV1ListInstanceAddonErrorsResponse(SdkBaseModel):
    errors: Optional[dict[str, AkuityArgocdV1AddonErrorList]] = UNSET
    total_count: Optional[int] = Field(default=UNSET, alias="totalCount")


class AkuityArgocdV1ListInstanceAddonErrorsResponseDict(TypedDict):
    errors: NotRequired[dict[str, AkuityArgocdV1AddonErrorListDict]]
    total_count: NotRequired[int]
