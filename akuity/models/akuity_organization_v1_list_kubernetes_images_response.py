from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_image import AkuityOrganizationV1Image, AkuityOrganizationV1ImageDict


class AkuityOrganizationV1ListKubernetesImagesResponse(SdkBaseModel):
    count: Optional[int] = UNSET
    images: Optional[list[AkuityOrganizationV1Image]] = UNSET


class AkuityOrganizationV1ListKubernetesImagesResponseDict(TypedDict):
    count: NotRequired[int]
    images: NotRequired[list[AkuityOrganizationV1ImageDict]]
