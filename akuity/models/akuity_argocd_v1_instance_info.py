from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_applications_status import AkuityArgocdV1ApplicationsStatus, AkuityArgocdV1ApplicationsStatusDict
from .akuity_argocd_v1_certificate_status import AkuityArgocdV1CertificateStatus, AkuityArgocdV1CertificateStatusDict


class AkuityArgocdV1InstanceInfo(SdkBaseModel):
    applications_status: Optional[AkuityArgocdV1ApplicationsStatus] = Field(default=UNSET, alias="applicationsStatus")
    certificate_status: Optional[AkuityArgocdV1CertificateStatus] = Field(default=UNSET, alias="certificateStatus")


class AkuityArgocdV1InstanceInfoDict(TypedDict):
    applications_status: NotRequired[AkuityArgocdV1ApplicationsStatusDict]
    certificate_status: NotRequired[AkuityArgocdV1CertificateStatusDict]
