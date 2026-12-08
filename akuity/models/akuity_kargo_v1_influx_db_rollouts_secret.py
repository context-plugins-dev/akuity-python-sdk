from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityKargoV1InfluxDbRolloutsSecret(SdkBaseModel):
    auth_token: Optional[str] = Field(default=UNSET, alias="authToken")
    influxdb_address: Optional[str] = Field(default=UNSET, alias="influxdbAddress")
    org: Optional[str] = UNSET


class AkuityKargoV1InfluxDbRolloutsSecretDict(TypedDict):
    auth_token: NotRequired[str]
    influxdb_address: NotRequired[str]
    org: NotRequired[str]
