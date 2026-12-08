from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1NodeFiller(str, Enum):
    NODE_FILLER_UNSPECIFIED = "NODE_FILLER_UNSPECIFIED"
    NODE_FILLER_USAGE_CPU = "NODE_FILLER_USAGE_CPU"
    NODE_FILLER_USAGE_MEMORY = "NODE_FILLER_USAGE_MEMORY"
    NODE_FILLER_ALLOCATED_PODS = "NODE_FILLER_ALLOCATED_PODS"
    NODE_FILLER_USAGE_PODS = "NODE_FILLER_USAGE_PODS"

    __str__ = str.__str__


AkuityOrganizationV1NodeFillerOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1NodeFiller | str, open_enum_validator(AkuityOrganizationV1NodeFiller)
]
