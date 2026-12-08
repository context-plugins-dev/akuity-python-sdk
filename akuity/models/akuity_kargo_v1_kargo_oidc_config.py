from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_kargo_oidc_config_value import (
    AkuityKargoV1KargoOidcConfigValue,
    AkuityKargoV1KargoOidcConfigValueDict,
)
from .akuity_kargo_v1_kargo_predefined_account_data import (
    AkuityKargoV1KargoPredefinedAccountData,
    AkuityKargoV1KargoPredefinedAccountDataDict,
)


class AkuityKargoV1KargoOidcConfig(SdkBaseModel):
    additional_scopes: Optional[list[str]] = Field(default=UNSET, alias="additionalScopes")
    admin_account: Optional[AkuityKargoV1KargoPredefinedAccountData] = Field(default=UNSET, alias="adminAccount")
    cli_client_id: Optional[str] = Field(default=UNSET, alias="cliClientId")
    client_id: Optional[str] = Field(default=UNSET, alias="clientId")
    dex_config: Optional[str] = Field(default=UNSET, alias="dexConfig")
    dex_config_secret: Optional[dict[str, AkuityKargoV1KargoOidcConfigValue]] = Field(
        default=UNSET, alias="dexConfigSecret"
    )
    dex_enabled: Optional[bool] = Field(default=UNSET, alias="dexEnabled")
    enabled: Optional[bool] = UNSET
    issuer_url: Optional[str] = Field(default=UNSET, alias="issuerUrl")
    project_creator_account: Optional[AkuityKargoV1KargoPredefinedAccountData] = Field(
        default=UNSET, alias="projectCreatorAccount"
    )
    user_account: Optional[AkuityKargoV1KargoPredefinedAccountData] = Field(default=UNSET, alias="userAccount")
    viewer_account: Optional[AkuityKargoV1KargoPredefinedAccountData] = Field(default=UNSET, alias="viewerAccount")


class AkuityKargoV1KargoOidcConfigDict(TypedDict):
    additional_scopes: NotRequired[list[str]]
    admin_account: NotRequired[AkuityKargoV1KargoPredefinedAccountDataDict]
    cli_client_id: NotRequired[str]
    client_id: NotRequired[str]
    dex_config: NotRequired[str]
    dex_config_secret: NotRequired[dict[str, AkuityKargoV1KargoOidcConfigValueDict]]
    dex_enabled: NotRequired[bool]
    enabled: NotRequired[bool]
    issuer_url: NotRequired[str]
    project_creator_account: NotRequired[AkuityKargoV1KargoPredefinedAccountDataDict]
    user_account: NotRequired[AkuityKargoV1KargoPredefinedAccountDataDict]
    viewer_account: NotRequired[AkuityKargoV1KargoPredefinedAccountDataDict]
