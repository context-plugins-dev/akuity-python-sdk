from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_argo_cd_application import (
    AkuityOrganizationV1ArgoCdApplication,
    AkuityOrganizationV1ArgoCdApplicationDict,
)


class AkuityOrganizationV1ListArgoCdApplicationsResponse(SdkBaseModel):
    applications: Optional[list[AkuityOrganizationV1ArgoCdApplication]] = UNSET


class AkuityOrganizationV1ListArgoCdApplicationsResponseDict(TypedDict):
    applications: NotRequired[list[AkuityOrganizationV1ArgoCdApplicationDict]]
