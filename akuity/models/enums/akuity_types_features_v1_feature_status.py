from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityTypesFeaturesV1FeatureStatus(str, Enum):
    FEATURE_STATUS_UNSPECIFIED = "FEATURE_STATUS_UNSPECIFIED"
    FEATURE_STATUS_NOT_AVAILABLE = "FEATURE_STATUS_NOT_AVAILABLE"
    FEATURE_STATUS_ENABLED = "FEATURE_STATUS_ENABLED"
    FEATURE_STATUS_DISABLED = "FEATURE_STATUS_DISABLED"

    __str__ = str.__str__


AkuityTypesFeaturesV1FeatureStatusOrStr: TypeAlias = Annotated[
    AkuityTypesFeaturesV1FeatureStatus | str, open_enum_validator(AkuityTypesFeaturesV1FeatureStatus)
]
