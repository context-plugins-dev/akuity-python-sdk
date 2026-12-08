from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_id_info import AkuityOrganizationV1IdInfo, AkuityOrganizationV1IdInfoDict


class AkuityOrganizationV1PodInfo(SdkBaseModel):
    containers: Optional[list[AkuityOrganizationV1IdInfo]] = UNSET
    pod: Optional[AkuityOrganizationV1IdInfo] = UNSET


class AkuityOrganizationV1PodInfoDict(TypedDict):
    containers: NotRequired[list[AkuityOrganizationV1IdInfoDict]]
    pod: NotRequired[AkuityOrganizationV1IdInfoDict]
