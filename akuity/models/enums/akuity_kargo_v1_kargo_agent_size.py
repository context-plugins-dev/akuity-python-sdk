from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityKargoV1KargoAgentSize(str, Enum):
    KARGO_AGENT_SIZE_UNSPECIFIED = "KARGO_AGENT_SIZE_UNSPECIFIED"
    KARGO_AGENT_SIZE_SMALL = "KARGO_AGENT_SIZE_SMALL"
    KARGO_AGENT_SIZE_MEDIUM = "KARGO_AGENT_SIZE_MEDIUM"
    KARGO_AGENT_SIZE_LARGE = "KARGO_AGENT_SIZE_LARGE"

    __str__ = str.__str__


AkuityKargoV1KargoAgentSizeOrStr: TypeAlias = Annotated[
    AkuityKargoV1KargoAgentSize | str, open_enum_validator(AkuityKargoV1KargoAgentSize)
]
