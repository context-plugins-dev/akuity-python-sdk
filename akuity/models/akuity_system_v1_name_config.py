from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuitySystemV1NameConfig(SdkBaseModel):
    min_cluster_name_length: Optional[str] = Field(default=UNSET, alias="minClusterNameLength")
    min_instance_name_length: Optional[str] = Field(default=UNSET, alias="minInstanceNameLength")
    min_organization_name_length: Optional[str] = Field(default=UNSET, alias="minOrganizationNameLength")
    min_subdomain_name_length: Optional[str] = Field(default=UNSET, alias="minSubdomainNameLength")


class AkuitySystemV1NameConfigDict(TypedDict):
    min_cluster_name_length: NotRequired[str]
    min_instance_name_length: NotRequired[str]
    min_organization_name_length: NotRequired[str]
    min_subdomain_name_length: NotRequired[str]
