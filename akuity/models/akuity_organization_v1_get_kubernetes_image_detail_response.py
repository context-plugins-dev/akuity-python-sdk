from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_image import AkuityOrganizationV1Image, AkuityOrganizationV1ImageDict


class AkuityOrganizationV1GetKubernetesImageDetailResponse(SdkBaseModel):
    image: Optional[AkuityOrganizationV1Image] = UNSET


class AkuityOrganizationV1GetKubernetesImageDetailResponseDict(TypedDict):
    image: NotRequired[AkuityOrganizationV1ImageDict]
