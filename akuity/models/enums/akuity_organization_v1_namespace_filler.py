from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1NamespaceFiller(str, Enum):
    NAMESPACE_FILLER_UNSPECIFIED = "NAMESPACE_FILLER_UNSPECIFIED"
    NAMESPACE_FILLER_USAGE_CPU = "NAMESPACE_FILLER_USAGE_CPU"
    NAMESPACE_FILLER_USAGE_MEMORY = "NAMESPACE_FILLER_USAGE_MEMORY"
    NAMESPACE_FILLER_USAGE_TO_REQUEST_CPU = "NAMESPACE_FILLER_USAGE_TO_REQUEST_CPU"
    NAMESPACE_FILLER_USAGE_TO_REQUEST_MEMORY = "NAMESPACE_FILLER_USAGE_TO_REQUEST_MEMORY"

    __str__ = str.__str__


AkuityOrganizationV1NamespaceFillerOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1NamespaceFiller | str, open_enum_validator(AkuityOrganizationV1NamespaceFiller)
]
