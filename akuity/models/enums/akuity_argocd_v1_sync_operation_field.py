from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityArgocdV1SyncOperationField(str, Enum):
    SYNC_OPERATION_FIELD_UNSPECIFIED = "SYNC_OPERATION_FIELD_UNSPECIFIED"
    SYNC_OPERATION_FIELD_APPS = "SYNC_OPERATION_FIELD_APPS"
    SYNC_OPERATION_FIELD_PROJECTS = "SYNC_OPERATION_FIELD_PROJECTS"
    SYNC_OPERATION_FIELD_INITIATORS = "SYNC_OPERATION_FIELD_INITIATORS"
    SYNC_OPERATION_FIELD_REPOS = "SYNC_OPERATION_FIELD_REPOS"
    SYNC_OPERATION_FIELD_INSTANCE_NAMES = "SYNC_OPERATION_FIELD_INSTANCE_NAMES"

    __str__ = str.__str__


AkuityArgocdV1SyncOperationFieldOrStr: TypeAlias = Annotated[
    AkuityArgocdV1SyncOperationField | str, open_enum_validator(AkuityArgocdV1SyncOperationField)
]
