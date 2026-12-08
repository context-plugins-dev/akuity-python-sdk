from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_ai_custom_model import (
    AkuityOrganizationV1AiCustomModel,
    AkuityOrganizationV1AiCustomModelDict,
)
from .akuity_organization_v1_ai_tool_policy import (
    AkuityOrganizationV1AiToolPolicy,
    AkuityOrganizationV1AiToolPolicyDict,
)


class AkuityOrganizationV1AiSettings(SdkBaseModel):
    custom_models: Optional[list[AkuityOrganizationV1AiCustomModel]] = Field(default=UNSET, alias="customModels")
    model_version: Optional[str] = Field(default=UNSET, alias="modelVersion")
    tool_policies: Optional[list[AkuityOrganizationV1AiToolPolicy]] = Field(default=UNSET, alias="toolPolicies")


class AkuityOrganizationV1AiSettingsDict(TypedDict):
    custom_models: NotRequired[list[AkuityOrganizationV1AiCustomModelDict]]
    model_version: NotRequired[str]
    tool_policies: NotRequired[list[AkuityOrganizationV1AiToolPolicyDict]]
