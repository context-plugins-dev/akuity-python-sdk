from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1PodFiller(str, Enum):
    POD_FILLER_UNSPECIFIED = "POD_FILLER_UNSPECIFIED"
    POD_FILLER_USAGE_CPU = "POD_FILLER_USAGE_CPU"
    POD_FILLER_USAGE_MEMORY = "POD_FILLER_USAGE_MEMORY"
    POD_FILLER_STATUS = "POD_FILLER_STATUS"

    __str__ = str.__str__


AkuityOrganizationV1PodFillerOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1PodFiller | str, open_enum_validator(AkuityOrganizationV1PodFiller)
]
