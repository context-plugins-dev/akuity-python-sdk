from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .akuity_accesscontrol_v1_permissions import AkuityAccesscontrolV1Permissions, AkuityAccesscontrolV1PermissionsDict
from .akuity_organization_v1_ai_settings import AkuityOrganizationV1AiSettings, AkuityOrganizationV1AiSettingsDict
from .akuity_organization_v1_mfa_settings import AkuityOrganizationV1MfaSettings, AkuityOrganizationV1MfaSettingsDict
from .akuity_organization_v1_organization_status import (
    AkuityOrganizationV1OrganizationStatus,
    AkuityOrganizationV1OrganizationStatusDict,
)
from .akuity_types_features_v1_organization_quota import (
    AkuityTypesFeaturesV1OrganizationQuota,
    AkuityTypesFeaturesV1OrganizationQuotaDict,
)
from .akuity_types_features_v1_organization_usage import (
    AkuityTypesFeaturesV1OrganizationUsage,
    AkuityTypesFeaturesV1OrganizationUsageDict,
)


class AkuityOrganizationV1Organization(SdkBaseModel):
    ai_settings: Optional[AkuityOrganizationV1AiSettings] = Field(default=UNSET, alias="aiSettings")
    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createTime")
    id: Optional[str] = UNSET
    max_applications: Optional[str] = Field(default=UNSET, alias="maxApplications")
    max_clusters: Optional[str] = Field(default=UNSET, alias="maxClusters")
    max_instances: Optional[str] = Field(default=UNSET, alias="maxInstances")
    mfa_settings: Optional[AkuityOrganizationV1MfaSettings] = Field(default=UNSET, alias="mfaSettings")
    name: Optional[str] = UNSET
    permissions: Optional[AkuityAccesscontrolV1Permissions] = UNSET
    plan: Optional[str] = UNSET
    quota: Optional[AkuityTypesFeaturesV1OrganizationQuota] = UNSET
    status: Optional[AkuityOrganizationV1OrganizationStatus] = UNSET
    usage: Optional[AkuityTypesFeaturesV1OrganizationUsage] = UNSET


class AkuityOrganizationV1OrganizationDict(TypedDict):
    ai_settings: NotRequired[AkuityOrganizationV1AiSettingsDict]
    create_time: NotRequired[RFC3339DateTime]
    id: NotRequired[str]
    max_applications: NotRequired[str]
    max_clusters: NotRequired[str]
    max_instances: NotRequired[str]
    mfa_settings: NotRequired[AkuityOrganizationV1MfaSettingsDict]
    name: NotRequired[str]
    permissions: NotRequired[AkuityAccesscontrolV1PermissionsDict]
    plan: NotRequired[str]
    quota: NotRequired[AkuityTypesFeaturesV1OrganizationQuotaDict]
    status: NotRequired[AkuityOrganizationV1OrganizationStatusDict]
    usage: NotRequired[AkuityTypesFeaturesV1OrganizationUsageDict]
