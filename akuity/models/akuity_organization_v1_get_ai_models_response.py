from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1GetAiModelsResponse(SdkBaseModel):
    main_model: Optional[str] = Field(default=UNSET, alias="mainModel")
    models: Optional[list[str]] = UNSET


class AkuityOrganizationV1GetAiModelsResponseDict(TypedDict):
    main_model: NotRequired[str]
    models: NotRequired[list[str]]
