from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityArgocdV1ManagedSecretType(str, Enum):
    MANAGED_SECRET_TYPE_UNSPECIFIED = "MANAGED_SECRET_TYPE_UNSPECIFIED"
    MANAGED_SECRET_TYPE_REPO_CREDS = "MANAGED_SECRET_TYPE_REPO_CREDS"
    MANAGED_SECRET_TYPE_REPOSITORY = "MANAGED_SECRET_TYPE_REPOSITORY"

    __str__ = str.__str__


AkuityArgocdV1ManagedSecretTypeOrStr: TypeAlias = Annotated[
    AkuityArgocdV1ManagedSecretType | str, open_enum_validator(AkuityArgocdV1ManagedSecretType)
]
