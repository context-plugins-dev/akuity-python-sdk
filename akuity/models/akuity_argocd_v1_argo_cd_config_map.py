from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_argo_cd_alert_config import AkuityArgocdV1ArgoCdAlertConfig, AkuityArgocdV1ArgoCdAlertConfigDict
from .akuity_argocd_v1_argo_cd_banner_config import (
    AkuityArgocdV1ArgoCdBannerConfig,
    AkuityArgocdV1ArgoCdBannerConfigDict,
)
from .akuity_argocd_v1_argo_cd_deep_links import AkuityArgocdV1ArgoCdDeepLinks, AkuityArgocdV1ArgoCdDeepLinksDict
from .akuity_argocd_v1_argo_cd_google_analytics_config import (
    AkuityArgocdV1ArgoCdGoogleAnalyticsConfig,
    AkuityArgocdV1ArgoCdGoogleAnalyticsConfigDict,
)
from .akuity_argocd_v1_argo_cd_helm_settings import (
    AkuityArgocdV1ArgoCdHelmSettings,
    AkuityArgocdV1ArgoCdHelmSettingsDict,
)
from .akuity_argocd_v1_argo_cd_kustomize_settings import (
    AkuityArgocdV1ArgoCdKustomizeSettings,
    AkuityArgocdV1ArgoCdKustomizeSettingsDict,
)
from .akuity_argocd_v1_argo_cd_resource_settings import (
    AkuityArgocdV1ArgoCdResourceSettings,
    AkuityArgocdV1ArgoCdResourceSettingsDict,
)
from .akuity_argocd_v1_argo_cd_status_badge_config import (
    AkuityArgocdV1ArgoCdStatusBadgeConfig,
    AkuityArgocdV1ArgoCdStatusBadgeConfigDict,
)
from .akuity_argocd_v1_argo_cd_web_terminal_config import (
    AkuityArgocdV1ArgoCdWebTerminalConfig,
    AkuityArgocdV1ArgoCdWebTerminalConfigDict,
)


class AkuityArgocdV1ArgoCdConfigMap(SdkBaseModel):
    admin_enabled: Optional[bool] = Field(default=UNSET, alias="adminEnabled")
    allow_anonymous_user: Optional[bool] = Field(default=UNSET, alias="allowAnonymousUser")
    banner: Optional[AkuityArgocdV1ArgoCdBannerConfig] = UNSET
    chat: Optional[AkuityArgocdV1ArgoCdAlertConfig] = UNSET
    deep_links: Optional[AkuityArgocdV1ArgoCdDeepLinks] = Field(default=UNSET, alias="deepLinks")
    dex_config: Optional[str] = Field(default=UNSET, alias="dexConfig")
    google_analytics: Optional[AkuityArgocdV1ArgoCdGoogleAnalyticsConfig] = Field(
        default=UNSET, alias="googleAnalytics"
    )
    helm_settings: Optional[AkuityArgocdV1ArgoCdHelmSettings] = Field(default=UNSET, alias="helmSettings")
    instance_label_key: Optional[str] = Field(default=UNSET, alias="instanceLabelKey")
    kustomize_settings: Optional[AkuityArgocdV1ArgoCdKustomizeSettings] = Field(
        default=UNSET, alias="kustomizeSettings"
    )
    logs_rbac_enabled: Optional[bool] = Field(default=UNSET, alias="logsRbacEnabled")
    oidc_config: Optional[str] = Field(default=UNSET, alias="oidcConfig")
    resource_settings: Optional[AkuityArgocdV1ArgoCdResourceSettings] = Field(default=UNSET, alias="resourceSettings")
    status_badge: Optional[AkuityArgocdV1ArgoCdStatusBadgeConfig] = Field(default=UNSET, alias="statusBadge")
    users_session_duration: Optional[str] = Field(default=UNSET, alias="usersSessionDuration")
    web_terminal: Optional[AkuityArgocdV1ArgoCdWebTerminalConfig] = Field(default=UNSET, alias="webTerminal")


class AkuityArgocdV1ArgoCdConfigMapDict(TypedDict):
    admin_enabled: NotRequired[bool]
    allow_anonymous_user: NotRequired[bool]
    banner: NotRequired[AkuityArgocdV1ArgoCdBannerConfigDict]
    chat: NotRequired[AkuityArgocdV1ArgoCdAlertConfigDict]
    deep_links: NotRequired[AkuityArgocdV1ArgoCdDeepLinksDict]
    dex_config: NotRequired[str]
    google_analytics: NotRequired[AkuityArgocdV1ArgoCdGoogleAnalyticsConfigDict]
    helm_settings: NotRequired[AkuityArgocdV1ArgoCdHelmSettingsDict]
    instance_label_key: NotRequired[str]
    kustomize_settings: NotRequired[AkuityArgocdV1ArgoCdKustomizeSettingsDict]
    logs_rbac_enabled: NotRequired[bool]
    oidc_config: NotRequired[str]
    resource_settings: NotRequired[AkuityArgocdV1ArgoCdResourceSettingsDict]
    status_badge: NotRequired[AkuityArgocdV1ArgoCdStatusBadgeConfigDict]
    users_session_duration: NotRequired[str]
    web_terminal: NotRequired[AkuityArgocdV1ArgoCdWebTerminalConfigDict]
