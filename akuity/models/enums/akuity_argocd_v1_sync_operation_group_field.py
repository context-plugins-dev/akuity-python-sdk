from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityArgocdV1SyncOperationGroupField(str, Enum):
    SYNC_OPERATION_GROUP_FIELD_UNSPECIFIED = "SYNC_OPERATION_GROUP_FIELD_UNSPECIFIED"
    SYNC_OPERATION_GROUP_FIELD_APPS = "SYNC_OPERATION_GROUP_FIELD_APPS"
    SYNC_OPERATION_GROUP_FIELD_PROJECTS = "SYNC_OPERATION_GROUP_FIELD_PROJECTS"
    SYNC_OPERATION_GROUP_FIELD_INITIATORS = "SYNC_OPERATION_GROUP_FIELD_INITIATORS"
    SYNC_OPERATION_GROUP_FIELD_INSTANCE_NAMES = "SYNC_OPERATION_GROUP_FIELD_INSTANCE_NAMES"
    SYNC_OPERATION_GROUP_FIELD_STATUS = "SYNC_OPERATION_GROUP_FIELD_STATUS"

    __str__ = str.__str__


AkuityArgocdV1SyncOperationGroupFieldOrStr: TypeAlias = Annotated[
    AkuityArgocdV1SyncOperationGroupField | str, open_enum_validator(AkuityArgocdV1SyncOperationGroupField)
]
