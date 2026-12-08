from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1SyncStatus(str, Enum):
    SYNC_STATUS_UNSPECIFIED = "SYNC_STATUS_UNSPECIFIED"
    SYNC_STATUS_SYNCED = "SYNC_STATUS_SYNCED"
    SYNC_STATUS_OUT_OF_SYNC = "SYNC_STATUS_OUT_OF_SYNC"
    SYNC_STATUS_UNKNOWN = "SYNC_STATUS_UNKNOWN"

    __str__ = str.__str__


AkuityOrganizationV1SyncStatusOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1SyncStatus | str, open_enum_validator(AkuityOrganizationV1SyncStatus)
]
