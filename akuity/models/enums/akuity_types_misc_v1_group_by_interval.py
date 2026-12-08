from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityTypesMiscV1GroupByInterval(str, Enum):
    GROUP_BY_INTERVAL_UNSPECIFIED = "GROUP_BY_INTERVAL_UNSPECIFIED"
    GROUP_BY_INTERVAL_MINUTE = "GROUP_BY_INTERVAL_MINUTE"
    GROUP_BY_INTERVAL_HOUR = "GROUP_BY_INTERVAL_HOUR"
    GROUP_BY_INTERVAL_DAY = "GROUP_BY_INTERVAL_DAY"
    GROUP_BY_INTERVAL_WEEK = "GROUP_BY_INTERVAL_WEEK"
    GROUP_BY_INTERVAL_MONTH = "GROUP_BY_INTERVAL_MONTH"
    GROUP_BY_INTERVAL_YEAR = "GROUP_BY_INTERVAL_YEAR"

    __str__ = str.__str__


AkuityTypesMiscV1GroupByIntervalOrStr: TypeAlias = Annotated[
    AkuityTypesMiscV1GroupByInterval | str, open_enum_validator(AkuityTypesMiscV1GroupByInterval)
]
