from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_bucket_rate_limiting import (
    AkuityArgocdV1BucketRateLimiting,
    AkuityArgocdV1BucketRateLimitingDict,
)
from .akuity_argocd_v1_item_rate_limiting import AkuityArgocdV1ItemRateLimiting, AkuityArgocdV1ItemRateLimitingDict


class AkuityArgocdV1AppReconciliationsRateLimiting(SdkBaseModel):
    bucket_rate_limiting: Optional[AkuityArgocdV1BucketRateLimiting] = Field(default=UNSET, alias="bucketRateLimiting")
    item_rate_limiting: Optional[AkuityArgocdV1ItemRateLimiting] = Field(default=UNSET, alias="itemRateLimiting")


class AkuityArgocdV1AppReconciliationsRateLimitingDict(TypedDict):
    bucket_rate_limiting: NotRequired[AkuityArgocdV1BucketRateLimitingDict]
    item_rate_limiting: NotRequired[AkuityArgocdV1ItemRateLimitingDict]
