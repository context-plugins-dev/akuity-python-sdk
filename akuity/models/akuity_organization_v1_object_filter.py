from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1ObjectFilter(SdkBaseModel):
    enabled: Optional[bool] = UNSET
    include_child_objects: Optional[bool] = Field(default=UNSET, alias="includeChildObjects")
    object_group: Optional[list[str]] = Field(default=UNSET, alias="objectGroup")
    object_kind: Optional[list[str]] = Field(default=UNSET, alias="objectKind")
    object_name: Optional[list[str]] = Field(default=UNSET, alias="objectName")
    object_parent_application_name: Optional[list[str]] = Field(default=UNSET, alias="objectParentApplicationName")
    object_parent_kargo_project_name: Optional[list[str]] = Field(default=UNSET, alias="objectParentKargoProjectName")
    object_parent_name: Optional[list[str]] = Field(default=UNSET, alias="objectParentName")
    object_parent_parent_name: Optional[list[str]] = Field(default=UNSET, alias="objectParentParentName")


class AkuityOrganizationV1ObjectFilterDict(TypedDict):
    enabled: NotRequired[bool]
    include_child_objects: NotRequired[bool]
    object_group: NotRequired[list[str]]
    object_kind: NotRequired[list[str]]
    object_name: NotRequired[list[str]]
    object_parent_application_name: NotRequired[list[str]]
    object_parent_kargo_project_name: NotRequired[list[str]]
    object_parent_name: NotRequired[list[str]]
    object_parent_parent_name: NotRequired[list[str]]
