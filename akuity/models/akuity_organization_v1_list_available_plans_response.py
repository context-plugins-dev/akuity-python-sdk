from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_plan import AkuityOrganizationV1Plan, AkuityOrganizationV1PlanDict


class AkuityOrganizationV1ListAvailablePlansResponse(SdkBaseModel):
    plans: Optional[list[AkuityOrganizationV1Plan]] = UNSET


class AkuityOrganizationV1ListAvailablePlansResponseDict(TypedDict):
    plans: NotRequired[list[AkuityOrganizationV1PlanDict]]
