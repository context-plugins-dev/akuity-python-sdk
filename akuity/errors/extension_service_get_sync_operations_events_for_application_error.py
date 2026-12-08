from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

ExtensionServiceGetSyncOperationsEventsForApplicationErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _ExtensionServiceGetSyncOperationsEventsForApplicationError:
    def map(self, status_code: int, content: bytes) -> ExtensionServiceGetSyncOperationsEventsForApplicationErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


extension_service_get_sync_operations_events_for_application_error_mapper: Final[
    ErrorMapper[ExtensionServiceGetSyncOperationsEventsForApplicationErrorBody]
] = _ExtensionServiceGetSyncOperationsEventsForApplicationError()
