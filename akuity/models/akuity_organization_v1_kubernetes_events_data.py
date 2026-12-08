from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AkuityOrganizationV1KubernetesEventsData(SdkBaseModel):
    count: Optional[int] = UNSET
    event_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="eventTimestamp")
    first_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="firstTimestamp")
    last_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastTimestamp")
    message: Optional[str] = UNSET
    reason: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    uid: Optional[str] = UNSET


class AkuityOrganizationV1KubernetesEventsDataDict(TypedDict):
    count: NotRequired[int]
    event_timestamp: NotRequired[RFC3339DateTime]
    first_timestamp: NotRequired[RFC3339DateTime]
    last_timestamp: NotRequired[RFC3339DateTime]
    message: NotRequired[str]
    reason: NotRequired[str]
    type_: NotRequired[str]
    uid: NotRequired[str]
