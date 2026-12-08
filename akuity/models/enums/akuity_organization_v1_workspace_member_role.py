from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1WorkspaceMemberRole(str, Enum):
    WORKSPACE_MEMBER_ROLE_UNSPECIFIED = "WORKSPACE_MEMBER_ROLE_UNSPECIFIED"
    WORKSPACE_MEMBER_ROLE_MEMBER = "WORKSPACE_MEMBER_ROLE_MEMBER"
    WORKSPACE_MEMBER_ROLE_ADMIN = "WORKSPACE_MEMBER_ROLE_ADMIN"

    __str__ = str.__str__


AkuityOrganizationV1WorkspaceMemberRoleOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1WorkspaceMemberRole | str, open_enum_validator(AkuityOrganizationV1WorkspaceMemberRole)
]
