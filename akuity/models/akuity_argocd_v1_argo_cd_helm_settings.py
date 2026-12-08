from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ArgoCdHelmSettings(SdkBaseModel):
    enabled: Optional[bool] = UNSET
    value_file_schemas: Optional[str] = Field(default=UNSET, alias="valueFileSchemas")


class AkuityArgocdV1ArgoCdHelmSettingsDict(TypedDict):
    enabled: NotRequired[bool]
    value_file_schemas: NotRequired[str]
