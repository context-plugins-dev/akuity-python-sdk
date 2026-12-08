from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1HelmValues(SdkBaseModel):
    yaml_paths: Optional[list[str]] = Field(default=UNSET, alias="yamlPaths")


class AkuityArgocdV1HelmValuesDict(TypedDict):
    yaml_paths: NotRequired[list[str]]
