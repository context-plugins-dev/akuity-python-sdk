from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1ApplicationGroupBy(str, Enum):
    APPLICATION_GROUP_BY_UNSPECIFIED = "APPLICATION_GROUP_BY_UNSPECIFIED"
    APPLICATION_GROUP_BY_CLUSTER = "APPLICATION_GROUP_BY_CLUSTER"

    __str__ = str.__str__


AkuityOrganizationV1ApplicationGroupByOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1ApplicationGroupBy | str, open_enum_validator(AkuityOrganizationV1ApplicationGroupBy)
]
