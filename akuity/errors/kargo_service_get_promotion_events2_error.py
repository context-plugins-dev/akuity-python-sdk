from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.google_rpc_status import GoogleRpcStatus

KargoServiceGetPromotionEvents2ErrorBody: TypeAlias = GoogleRpcStatus | RawError


@dataclass(frozen=True, slots=True)
class _KargoServiceGetPromotionEvents2Error:
    def map(self, status_code: int, content: bytes) -> KargoServiceGetPromotionEvents2ErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[GoogleRpcStatus](content)
            case _:
                return RawError(status_code, content)


kargo_service_get_promotion_events2_error_mapper: Final[
    ErrorMapper[KargoServiceGetPromotionEvents2ErrorBody]
] = _KargoServiceGetPromotionEvents2Error()
