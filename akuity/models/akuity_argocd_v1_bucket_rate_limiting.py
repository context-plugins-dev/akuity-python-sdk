from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1BucketRateLimiting(SdkBaseModel):
    bucket_qps: Optional[int] = Field(default=UNSET, alias="bucketQps")
    bucket_size: Optional[int] = Field(default=UNSET, alias="bucketSize")
    enabled: Optional[bool] = UNSET


class AkuityArgocdV1BucketRateLimitingDict(TypedDict):
    bucket_qps: NotRequired[int]
    bucket_size: NotRequired[int]
    enabled: NotRequired[bool]
