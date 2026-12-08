from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

ArgoCdServiceUpsertInstanceAccountErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _ArgoCdServiceUpsertInstanceAccountError:
    def map(self, status_code: int, content: bytes) -> ArgoCdServiceUpsertInstanceAccountErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


argo_cd_service_upsert_instance_account_error_mapper: Final[
    ErrorMapper[ArgoCdServiceUpsertInstanceAccountErrorBody]
] = _ArgoCdServiceUpsertInstanceAccountError()
