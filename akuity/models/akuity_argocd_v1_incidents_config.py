from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_incident_webhook_config import (
    AkuityArgocdV1IncidentWebhookConfig,
    AkuityArgocdV1IncidentWebhookConfigDict,
)
from .akuity_argocd_v1_incidents_grouping_config import (
    AkuityArgocdV1IncidentsGroupingConfig,
    AkuityArgocdV1IncidentsGroupingConfigDict,
)
from .akuity_argocd_v1_target_selector import AkuityArgocdV1TargetSelector, AkuityArgocdV1TargetSelectorDict


class AkuityArgocdV1IncidentsConfig(SdkBaseModel):
    grouping: Optional[AkuityArgocdV1IncidentsGroupingConfig] = UNSET
    triggers: Optional[list[AkuityArgocdV1TargetSelector]] = UNSET
    webhooks: Optional[list[AkuityArgocdV1IncidentWebhookConfig]] = UNSET


class AkuityArgocdV1IncidentsConfigDict(TypedDict):
    grouping: NotRequired[AkuityArgocdV1IncidentsGroupingConfigDict]
    triggers: NotRequired[list[AkuityArgocdV1TargetSelectorDict]]
    webhooks: NotRequired[list[AkuityArgocdV1IncidentWebhookConfigDict]]
