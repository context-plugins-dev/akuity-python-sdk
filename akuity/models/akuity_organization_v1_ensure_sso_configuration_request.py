from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_azure_adsso_options import (
    AkuityOrganizationV1AzureAdssoOptions,
    AkuityOrganizationV1AzureAdssoOptionsDict,
)
from .akuity_organization_v1_google_workspace_sso_options import (
    AkuityOrganizationV1GoogleWorkspaceSsoOptions,
    AkuityOrganizationV1GoogleWorkspaceSsoOptionsDict,
)
from .akuity_organization_v1_oidcsso_options import (
    AkuityOrganizationV1OidcssoOptions,
    AkuityOrganizationV1OidcssoOptionsDict,
)
from .akuity_organization_v1_okta_sso_options import (
    AkuityOrganizationV1OktaSsoOptions,
    AkuityOrganizationV1OktaSsoOptionsDict,
)
from .akuity_organization_v1_samlsso_options import (
    AkuityOrganizationV1SamlssoOptions,
    AkuityOrganizationV1SamlssoOptionsDict,
)


class AkuityOrganizationV1EnsureSsoConfigurationRequest(SdkBaseModel):
    auto_add_member: Optional[bool] = Field(default=UNSET, alias="autoAddMember")
    azure_ad: Optional[AkuityOrganizationV1AzureAdssoOptions] = Field(default=UNSET, alias="azureAd")
    enforce_sso: Optional[bool] = Field(default=UNSET, alias="enforceSso")
    google_workspace: Optional[AkuityOrganizationV1GoogleWorkspaceSsoOptions] = Field(
        default=UNSET, alias="googleWorkspace"
    )
    group_claims: Optional[list[str]] = Field(default=UNSET, alias="groupClaims")
    id: Optional[str] = UNSET
    oidc: Optional[AkuityOrganizationV1OidcssoOptions] = UNSET
    okta: Optional[AkuityOrganizationV1OktaSsoOptions] = UNSET
    saml: Optional[AkuityOrganizationV1SamlssoOptions] = UNSET


class AkuityOrganizationV1EnsureSsoConfigurationRequestDict(TypedDict):
    auto_add_member: NotRequired[bool]
    azure_ad: NotRequired[AkuityOrganizationV1AzureAdssoOptionsDict]
    enforce_sso: NotRequired[bool]
    google_workspace: NotRequired[AkuityOrganizationV1GoogleWorkspaceSsoOptionsDict]
    group_claims: NotRequired[list[str]]
    id: NotRequired[str]
    oidc: NotRequired[AkuityOrganizationV1OidcssoOptionsDict]
    okta: NotRequired[AkuityOrganizationV1OktaSsoOptionsDict]
    saml: NotRequired[AkuityOrganizationV1SamlssoOptionsDict]
