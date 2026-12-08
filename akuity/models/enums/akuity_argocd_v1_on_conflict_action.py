from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityArgocdV1OnConflictAction(str, Enum):
    ON_CONFLICT_ACTION_UNSPECIFIED = "ON_CONFLICT_ACTION_UNSPECIFIED"
    ON_CONFLICT_ACTION_SKIP = "ON_CONFLICT_ACTION_SKIP"
    ON_CONFLICT_ACTION_OVERWRITE = "ON_CONFLICT_ACTION_OVERWRITE"

    __str__ = str.__str__


AkuityArgocdV1OnConflictActionOrStr: TypeAlias = Annotated[
    AkuityArgocdV1OnConflictAction | str, open_enum_validator(AkuityArgocdV1OnConflictAction)
]
