from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

ArgoCdServiceWatchAddonMarketplaceInstalls1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _ArgoCdServiceWatchAddonMarketplaceInstalls1Error:
    def map(self, status_code: int, content: bytes) -> ArgoCdServiceWatchAddonMarketplaceInstalls1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


argo_cd_service_watch_addon_marketplace_installs1_error_mapper: Final[
    ErrorMapper[ArgoCdServiceWatchAddonMarketplaceInstalls1ErrorBody]
] = _ArgoCdServiceWatchAddonMarketplaceInstalls1Error()
