from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_akuity_intelligence import AkuityKargoV1AkuityIntelligence, AkuityKargoV1AkuityIntelligenceDict
from .akuity_kargo_v1_garbage_collector_config import (
    AkuityKargoV1GarbageCollectorConfig,
    AkuityKargoV1GarbageCollectorConfigDict,
)
from .akuity_kargo_v1_kargo_agent_customization import (
    AkuityKargoV1KargoAgentCustomization,
    AkuityKargoV1KargoAgentCustomizationDict,
)
from .akuity_kargo_v1_kargo_ip_allow_list_entry import (
    AkuityKargoV1KargoIpAllowListEntry,
    AkuityKargoV1KargoIpAllowListEntryDict,
)
from .akuity_types_secrets_v1_secrets_management_config import (
    AkuityTypesSecretsV1SecretsManagementConfig,
    AkuityTypesSecretsV1SecretsManagementConfigDict,
)


class AkuityKargoV1KargoInstanceSpec(SdkBaseModel):
    agent_customization_defaults: Optional[AkuityKargoV1KargoAgentCustomization] = Field(
        default=UNSET, alias="agentCustomizationDefaults"
    )
    akuity_intelligence: Optional[AkuityKargoV1AkuityIntelligence] = Field(default=UNSET, alias="akuityIntelligence")
    backend_ip_allow_list_enabled: Optional[bool] = Field(default=UNSET, alias="backendIpAllowListEnabled")
    default_shard_agent: Optional[str] = Field(default=UNSET, alias="defaultShardAgent")
    gc_config: Optional[AkuityKargoV1GarbageCollectorConfig] = Field(default=UNSET, alias="gcConfig")
    global_credentials_ns: Optional[list[str]] = Field(default=UNSET, alias="globalCredentialsNs")
    global_service_account_ns: Optional[list[str]] = Field(default=UNSET, alias="globalServiceAccountNs")
    ip_allow_list: Optional[list[AkuityKargoV1KargoIpAllowListEntry]] = Field(default=UNSET, alias="ipAllowList")
    promo_controller_enabled: Optional[bool] = Field(default=UNSET, alias="promoControllerEnabled")
    secrets: Optional[AkuityTypesSecretsV1SecretsManagementConfig] = UNSET


class AkuityKargoV1KargoInstanceSpecDict(TypedDict):
    agent_customization_defaults: NotRequired[AkuityKargoV1KargoAgentCustomizationDict]
    akuity_intelligence: NotRequired[AkuityKargoV1AkuityIntelligenceDict]
    backend_ip_allow_list_enabled: NotRequired[bool]
    default_shard_agent: NotRequired[str]
    gc_config: NotRequired[AkuityKargoV1GarbageCollectorConfigDict]
    global_credentials_ns: NotRequired[list[str]]
    global_service_account_ns: NotRequired[list[str]]
    ip_allow_list: NotRequired[list[AkuityKargoV1KargoIpAllowListEntryDict]]
    promo_controller_enabled: NotRequired[bool]
    secrets: NotRequired[AkuityTypesSecretsV1SecretsManagementConfigDict]
