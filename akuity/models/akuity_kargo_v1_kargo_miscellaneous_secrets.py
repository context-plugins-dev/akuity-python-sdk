from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_data_dog_rollouts_secret import (
    AkuityKargoV1DataDogRolloutsSecret,
    AkuityKargoV1DataDogRolloutsSecretDict,
)
from .akuity_kargo_v1_influx_db_rollouts_secret import (
    AkuityKargoV1InfluxDbRolloutsSecret,
    AkuityKargoV1InfluxDbRolloutsSecretDict,
)
from .akuity_kargo_v1_new_relic_rollouts_secret import (
    AkuityKargoV1NewRelicRolloutsSecret,
    AkuityKargoV1NewRelicRolloutsSecretDict,
)


class AkuityKargoV1KargoMiscellaneousSecrets(SdkBaseModel):
    datadog_rollouts_secret: Optional[AkuityKargoV1DataDogRolloutsSecret] = Field(
        default=UNSET, alias="datadogRolloutsSecret"
    )
    influxdb_rollouts_secret: Optional[AkuityKargoV1InfluxDbRolloutsSecret] = Field(
        default=UNSET, alias="influxdbRolloutsSecret"
    )
    newrelic_rollouts_secret: Optional[AkuityKargoV1NewRelicRolloutsSecret] = Field(
        default=UNSET, alias="newrelicRolloutsSecret"
    )


class AkuityKargoV1KargoMiscellaneousSecretsDict(TypedDict):
    datadog_rollouts_secret: NotRequired[AkuityKargoV1DataDogRolloutsSecretDict]
    influxdb_rollouts_secret: NotRequired[AkuityKargoV1InfluxDbRolloutsSecretDict]
    newrelic_rollouts_secret: NotRequired[AkuityKargoV1NewRelicRolloutsSecretDict]
