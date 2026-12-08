from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1ApplicationFiller(str, Enum):
    APPLICATION_FILLER_UNSPECIFIED = "APPLICATION_FILLER_UNSPECIFIED"
    APPLICATION_FILLER_HEALTH_STATUS = "APPLICATION_FILLER_HEALTH_STATUS"
    APPLICATION_FILLER_SYNC_STATUS = "APPLICATION_FILLER_SYNC_STATUS"

    __str__ = str.__str__


AkuityOrganizationV1ApplicationFillerOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1ApplicationFiller | str, open_enum_validator(AkuityOrganizationV1ApplicationFiller)
]
