from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1NamespaceGroupBy(str, Enum):
    NAMESPACE_GROUP_BY_UNSPECIFIED = "NAMESPACE_GROUP_BY_UNSPECIFIED"
    NAMESPACE_GROUP_BY_CLUSTER = "NAMESPACE_GROUP_BY_CLUSTER"

    __str__ = str.__str__


AkuityOrganizationV1NamespaceGroupByOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1NamespaceGroupBy | str, open_enum_validator(AkuityOrganizationV1NamespaceGroupBy)
]
