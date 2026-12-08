from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1AdditionalAttributeRule(SdkBaseModel):
    annotations: Optional[list[str]] = UNSET
    group: Optional[str] = UNSET
    kind: Optional[str] = UNSET
    labels: Optional[list[str]] = UNSET
    namespace: Optional[str] = UNSET


class AkuityArgocdV1AdditionalAttributeRuleDict(TypedDict):
    annotations: NotRequired[list[str]]
    group: NotRequired[str]
    kind: NotRequired[str]
    labels: NotRequired[list[str]]
    namespace: NotRequired[str]
