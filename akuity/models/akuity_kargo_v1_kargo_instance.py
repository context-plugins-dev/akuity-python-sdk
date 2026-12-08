from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .akuity_kargo_v1_certificate_status import AkuityKargoV1CertificateStatus, AkuityKargoV1CertificateStatusDict
from .akuity_kargo_v1_kargo_api_cm import AkuityKargoV1KargoApiCm, AkuityKargoV1KargoApiCmDict
from .akuity_kargo_v1_kargo_api_secret import AkuityKargoV1KargoApiSecret, AkuityKargoV1KargoApiSecretDict
from .akuity_kargo_v1_kargo_instance_spec import AkuityKargoV1KargoInstanceSpec, AkuityKargoV1KargoInstanceSpecDict
from .akuity_kargo_v1_kargo_miscellaneous_secrets import (
    AkuityKargoV1KargoMiscellaneousSecrets,
    AkuityKargoV1KargoMiscellaneousSecretsDict,
)
from .akuity_kargo_v1_kargo_oidc_config import AkuityKargoV1KargoOidcConfig, AkuityKargoV1KargoOidcConfigDict
from .akuity_types_status_health_v1_status import AkuityTypesStatusHealthV1Status, AkuityTypesStatusHealthV1StatusDict
from .akuity_types_status_reconciliation_v1_status import (
    AkuityTypesStatusReconciliationV1Status,
    AkuityTypesStatusReconciliationV1StatusDict,
)


class AkuityKargoV1KargoInstance(SdkBaseModel):
    api_cm: Optional[AkuityKargoV1KargoApiCm] = Field(default=UNSET, alias="apiCm")
    api_secret: Optional[AkuityKargoV1KargoApiSecret] = Field(default=UNSET, alias="apiSecret")
    certificate_status: Optional[AkuityKargoV1CertificateStatus] = Field(default=UNSET, alias="certificateStatus")
    controller_cm: Optional[dict[str, Any]] = Field(default=UNSET, alias="controllerCm")
    delete_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="deleteTime")
    description: Optional[str] = UNSET
    fqdn: Optional[str] = UNSET
    generation: Optional[int] = UNSET
    health_status: Optional[AkuityTypesStatusHealthV1Status] = Field(default=UNSET, alias="healthStatus")
    hostname: Optional[str] = UNSET
    id: Optional[str] = UNSET
    miscellaneous_secrets: Optional[AkuityKargoV1KargoMiscellaneousSecrets] = Field(
        default=UNSET, alias="miscellaneousSecrets"
    )
    name: Optional[str] = UNSET
    oidc_config: Optional[AkuityKargoV1KargoOidcConfig] = Field(default=UNSET, alias="oidcConfig")
    owner_organization_name: Optional[str] = Field(default=UNSET, alias="ownerOrganizationName")
    reconciliation_status: Optional[AkuityTypesStatusReconciliationV1Status] = Field(
        default=UNSET, alias="reconciliationStatus"
    )
    spec: Optional[AkuityKargoV1KargoInstanceSpec] = UNSET
    subdomain: Optional[str] = UNSET
    unsupported_version: Optional[bool] = Field(default=UNSET, alias="unsupportedVersion")
    version: Optional[str] = UNSET
    webhook_cm: Optional[dict[str, Any]] = Field(default=UNSET, alias="webhookCm")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityKargoV1KargoInstanceDict(TypedDict):
    api_cm: NotRequired[AkuityKargoV1KargoApiCmDict]
    api_secret: NotRequired[AkuityKargoV1KargoApiSecretDict]
    certificate_status: NotRequired[AkuityKargoV1CertificateStatusDict]
    controller_cm: NotRequired[dict[str, Any]]
    delete_time: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    fqdn: NotRequired[str]
    generation: NotRequired[int]
    health_status: NotRequired[AkuityTypesStatusHealthV1StatusDict]
    hostname: NotRequired[str]
    id: NotRequired[str]
    miscellaneous_secrets: NotRequired[AkuityKargoV1KargoMiscellaneousSecretsDict]
    name: NotRequired[str]
    oidc_config: NotRequired[AkuityKargoV1KargoOidcConfigDict]
    owner_organization_name: NotRequired[str]
    reconciliation_status: NotRequired[AkuityTypesStatusReconciliationV1StatusDict]
    spec: NotRequired[AkuityKargoV1KargoInstanceSpecDict]
    subdomain: NotRequired[str]
    unsupported_version: NotRequired[bool]
    version: NotRequired[str]
    webhook_cm: NotRequired[dict[str, Any]]
    workspace_id: NotRequired[str]
