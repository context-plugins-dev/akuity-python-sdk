from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_system_v1_banner_banner_link import AkuitySystemV1BannerBannerLink, AkuitySystemV1BannerBannerLinkDict


class AkuitySystemV1Banner(SdkBaseModel):
    closable: Optional[str] = UNSET
    links: Optional[list[AkuitySystemV1BannerBannerLink]] = UNSET
    message: Optional[str] = UNSET
    paid_customers_only: Optional[bool] = Field(default=UNSET, alias="paidCustomersOnly")
    title: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")


class AkuitySystemV1BannerDict(TypedDict):
    closable: NotRequired[str]
    links: NotRequired[list[AkuitySystemV1BannerBannerLinkDict]]
    message: NotRequired[str]
    paid_customers_only: NotRequired[bool]
    title: NotRequired[str]
    type_: NotRequired[str]
