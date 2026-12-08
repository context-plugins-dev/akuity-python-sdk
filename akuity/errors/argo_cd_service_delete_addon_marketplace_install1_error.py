from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

ArgoCdServiceDeleteAddonMarketplaceInstall1ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _ArgoCdServiceDeleteAddonMarketplaceInstall1Error:
    def map(self, status_code: int, content: bytes) -> ArgoCdServiceDeleteAddonMarketplaceInstall1ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


argo_cd_service_delete_addon_marketplace_install1_error_mapper: Final[
    ErrorMapper[ArgoCdServiceDeleteAddonMarketplaceInstall1ErrorBody]
] = _ArgoCdServiceDeleteAddonMarketplaceInstall1Error()
