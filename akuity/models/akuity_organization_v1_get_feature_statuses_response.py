from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_types_features_v1_feature_statuses import (
    AkuityTypesFeaturesV1FeatureStatuses,
    AkuityTypesFeaturesV1FeatureStatusesDict,
)


class AkuityOrganizationV1GetFeatureStatusesResponse(SdkBaseModel):
    feature_statuses: Optional[AkuityTypesFeaturesV1FeatureStatuses] = Field(default=UNSET, alias="featureStatuses")


class AkuityOrganizationV1GetFeatureStatusesResponseDict(TypedDict):
    feature_statuses: NotRequired[AkuityTypesFeaturesV1FeatureStatusesDict]
