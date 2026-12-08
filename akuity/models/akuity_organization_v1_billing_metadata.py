from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1BillingMetadata(SdkBaseModel):
    name: Optional[str] = UNSET


class AkuityOrganizationV1BillingMetadataDict(TypedDict):
    name: NotRequired[str]
