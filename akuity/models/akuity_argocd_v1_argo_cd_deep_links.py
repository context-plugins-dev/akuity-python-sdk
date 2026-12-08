from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_deep_link import AkuityArgocdV1DeepLink, AkuityArgocdV1DeepLinkDict


class AkuityArgocdV1ArgoCdDeepLinks(SdkBaseModel):
    application_links: Optional[list[AkuityArgocdV1DeepLink]] = Field(default=UNSET, alias="applicationLinks")
    project_links: Optional[list[AkuityArgocdV1DeepLink]] = Field(default=UNSET, alias="projectLinks")
    resource_links: Optional[list[AkuityArgocdV1DeepLink]] = Field(default=UNSET, alias="resourceLinks")


class AkuityArgocdV1ArgoCdDeepLinksDict(TypedDict):
    application_links: NotRequired[list[AkuityArgocdV1DeepLinkDict]]
    project_links: NotRequired[list[AkuityArgocdV1DeepLinkDict]]
    resource_links: NotRequired[list[AkuityArgocdV1DeepLinkDict]]
